"""python montar.py <nome> <pasta de quadros> <saida.mp4>: legendas, efeitos, musica e voz -> 1080x1920"""
import json, os, subprocess, sys, wave
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
B = Path(__file__).resolve().parent; RAIZ = B.parent; sys.path[:0] = [str(B), str(RAIZ)]
nome, pasta, saida = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]); FPS, W, H, SR = 24, 1080, 1920, 44100
R = json.loads((B / f"{nome}.json").read_text(encoding="utf-8")); D = B / "saida" / nome; T = json.loads((D / "tempos.json").read_text(encoding="utf-8")); total = T["total"]; N = round(total * FPS)
FONTE = str(RAIZ / "assets" / "fontes" / "Anton-Regular.ttf")

# ------------------------------------------------------------ som
def env(n, a, q): t = np.arange(n) / SR; return np.clip(t / a, 0, 1) * np.exp(-t / q)
def assobio(eco=True):
    n = int(1.25 * SR); t = np.arange(n) / SR; f = np.where(t < .42, 1500 + 500 * np.sin(np.pi * t / .42) ** 2, 1250 + 950 * np.clip((t - .5) / .35, 0, 1) ** 1.5); f = f * (1 + .012 * np.sin(2 * np.pi * 6.5 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.clip(t / .05, 0, 1) * (t < .42) * np.clip((.42 - t) / .06, 0, 1) + (t > .5) * np.clip((t - .5) / .05, 0, 1) * np.clip((1.1 - t) / .22, 0, 1))
    y = np.zeros(int(2.6 * SR)); y[:n] = x
    for d, g in ((.21, .4), (.47, .25), (.8, .14)): k = int(d * SR); y[k:k + n] += g * x[:max(0, min(n, len(y) - k))]
    return y * .5
def grilos(dur, rng):
    n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    for f, r, fa, p in ((4300, 2.1, 0, .2), (4750, 1.7, .4, .8), (3900, 1.35, .7, .5)):
        c = ((t * r + fa) % 1 < .32) * (.5 + .5 * np.sin(2 * np.pi * 31 * t)); x = np.sin(2 * np.pi * f * t) * c * .035; y[:, 0] += x * (1 - p); y[:, 1] += x * p
    v = np.convolve(rng.standard_normal(n), np.ones(90) / 90, "same") * .05 * (1 + .5 * np.sin(2 * np.pi * .13 * t)); return y + v[:, None]
def _planos(): return {n: (x, y) for n, x, y in json.loads((D / "planos.json").read_text(encoding="utf-8"))}
def som():
    import sfx
    rng = np.random.default_rng(5); mix = np.zeros((int((total + 3) * SR), 2)); g = grilos(total, rng); mix[:len(g)] += g
    P = _planos()
    def por(x, t, v, pan=.5):
        i = int(max(0, t) * SR); x = x[:len(mix) - i]; mix[i:i + len(x), 0] += x * v * 2 * (1 - pan); mix[i:i + len(x), 1] += x * v * 2 * pan
    for c in R.get("sons", []):
        x = assobio() if c["som"] == "assobio" else getattr(sfx, c["som"])(rng); por(x, P[c["plano"]][0] + c.get("mais", 0), c.get("vol", .3), c.get("pan", .5))
    for n, (a, b) in list(P.items())[1:]: por(sfx.whoosh(rng), a - .16, .1)
    p = np.abs(mix).max(); mix /= max(1, p / .9)
    with wave.open("fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype("<i2").tobytes())
som(); cred = ""; mus = None
try:
    import musica_real
    r = musica_real.gerar(total, [(0, total, R.get("musica", "misterio"))], "mus.wav", seed=R.get("semente_musica", 11))
    if r and Path("mus.wav").exists(): mus = "mus.wav"; cred = "\n".join(x[2] for x in r if len(x) > 2 and x[2])
except Exception as e: print("musica real falhou:", e)
if not mus:
    try: import musica; musica.gerar(total + 1, "misterio", "mus.wav", 3); mus = "mus.wav"
    except Exception as e: print("sem musica:", e)
Path("creditos.txt").write_text(cred, encoding="utf-8"); print("musica:", mus, cred[:80])
ent = ["-i", str(D / "voz.wav"), "-i", "fx.wav"] + (["-i", mus] if mus else [])
f = "[0]asplit=2[v][k];[1]volume=.85[e];" + ("[2]volume=.62[m0];[m0][k]sidechaincompress=threshold=.04:ratio=5:attack=20:release=350[m];[v]aformat=channel_layouts=stereo[vs];[vs][e][m]amix=3:normalize=0" if mus else "[k]anullsink;[v]aformat=channel_layouts=stereo[vs];[vs][e]amix=2:normalize=0") + f",loudnorm=I=-14:TP=-1.2:LRA=9,atrim=0:{total},afade=t=out:st={total-.35}:d=0.35,aresample=48000[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error", *ent, "-filter_complex", f, "-map", "[o]", "audio.wav"], check=True)

# ------------------------------------------------------------ legenda palavra a palavra
def blocos():
    out = []
    for fala in T["falas"]:
        toks = fala["texto"].split(); ps = fala["palavras"]; cur = []
        for i, (w, a, b) in enumerate(ps):
            tx = toks[i] if len(toks) == len(ps) else w; cur.append((tx.strip(".,?!:").upper() + ("?" if tx.endswith("?") else ""), a, b))
            if len(cur) == 3 or sum(len(x[0]) for x in cur) >= 13 or tx[-1] in ".,?!:" or i == len(ps) - 1: out.append(cur); cur = []
    r = []
    for i, bl in enumerate(out):
        prox = out[i + 1][0][1] if i + 1 < len(out) else total; r.append((bl[0][1] - .04, min(bl[-1][2] + .35, prox - .04), bl))
    return r
_c = {}
def sprite(bl, k):
    ch = (bl[0][1], k)
    if ch not in _c:
        s = 118; ws = [x[0] for x in bl]
        while True:
            ft = ImageFont.truetype(FONTE, s); esp = s * .24; L = [ft.getlength(w) for w in ws]; tot = sum(L) + esp * (len(ws) - 1)
            if tot <= 940: break
            s -= 4
        im = Image.new("RGBA", (W, s * 2)); d = ImageDraw.Draw(im); x = (W - tot) / 2
        for i, (w, l) in enumerate(zip(ws, L)): d.text((x, s * .3), w, font=ft, fill=(255, 206, 40) if i == k else (255, 255, 255), stroke_width=10, stroke_fill=(12, 10, 18)); x += l + esp
        _c[ch] = np.asarray(im)
    return _c[ch]
def colar(fr, a, y, op=1):
    h = a.shape[0]; al = a[:, :, 3]; ys = np.where(al.any(1))[0]; xs = np.where(al.any(0))[0]
    if not len(ys): return
    a = a[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; R_ = fr[y + ys[0]:y + ys[-1] + 1, xs[0]:xs[-1] + 1]; al = a[:, :, 3:].astype(np.uint16) * int(op * 256) >> 8; R_[:] = ((R_ * (255 - al) + a[:, :, :3] * al) // 255).astype(np.uint8)
BL = blocos()
def cartaz(linhas):
    im = Image.new("RGBA", (W, 420)); d = ImageDraw.Draw(im); y = 10
    for t, cor, s in linhas: ft = ImageFont.truetype(FONTE, s); d.text(((W - ft.getlength(t)) / 2, y), t, font=ft, fill=cor, stroke_width=11, stroke_fill=(12, 10, 18)); y += int(s * 1.28)
    return np.asarray(im)
VOTO = bool(R.get("pergunta")) and R["pergunta"][0].startswith("A: ")   # final com voto: as duas saidas ficam na tela desde o comeco da ultima fala
def corpo(t, m):
    while m > 60 and ImageFont.truetype(FONTE, m).getlength(t) > W * .86: m -= 4
    return m
FIM = None if not R.get("pergunta") else cartaz([(R["pergunta"][0], (255, 206, 40), corpo(R["pergunta"][0], 112)), (R["pergunta"][1], (120, 225, 255), corpo(R["pergunta"][1], 112)), ("COMENTA A LETRA", (255, 255, 255), 60)] if VOTO else [(R["pergunta"][0], (255, 255, 255), 74), (R["pergunta"][1], (255, 206, 40), 112)])
T_FIM = T["falas"][-1]["palavras"][0][1] if VOTO else T["falas"][-1]["palavras"][-1][2] - .15
yy, xx = np.mgrid[0:H, 0:W]; vin = np.clip(1.06 - .42 * (((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .72)) ** 2), .5, 1); vin = (vin * 255).astype(np.uint8)[:, :, None].repeat(3, 2)
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "audio.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(saida)], stdin=subprocess.PIPE)
falta = 0; ult = None
for i in range(N):
    im = cv2.imread(str(pasta / f"{i:05d}.jpg"))
    if im is None: falta += 1; im = ult
    ult = im; fr = cv2.cvtColor(cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4), cv2.COLOR_BGR2RGB); fr = cv2.multiply(fr, vin, scale=1 / 255); t = i / FPS
    for a, b, bl in BL:
        if a <= t < b: k = max([j for j, x in enumerate(bl) if x[1] - .03 <= t] or [0]); colar(fr, sprite(bl, k), 1330, min(1, (t - a) / .06 + .4))
    if FIM is not None and t > T_FIM: colar(fr, FIM, 200 if VOTO else 230, min(1, (t - T_FIM) / .2))
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print("quadros:", N, "faltando:", falta)
if falta > 6: raise SystemExit("faltam quadros demais")
q = cv2.imread(str(pasta / f"{R.get('capa', 34):05d}.jpg")); fr = cv2.cvtColor(cv2.resize(q, (W, H), interpolation=cv2.INTER_LANCZOS4), cv2.COLOR_BGR2RGB); colar(fr, cartaz([(a, tuple(b), c) for a, b, c in R["capa_texto"]]), 1270); Image.fromarray(fr).save("capa.jpg", quality=90)
