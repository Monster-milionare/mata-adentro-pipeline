"""python motor3d/instagram3d.py [--ver]: posta no Instagram o proximo episodio 3D que ja saiu no YouTube.
Nao guarda estado: olha as legendas da propria conta, entao enxerga tambem o que foi postado na mao e nunca repete."""
import json, os, re, subprocess, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
import requests
B = Path(__file__).resolve().parent; sys.path[:0] = [str(B.parent), str(B)]
import instagram
CONTA = "mataaadentro"; DIAS = 20; FOLGA_H = 5
BAIXAR = "https://github.com/Monster-milionare/mata-adentro-pipeline/releases/download/prontos3d/"

def quando(s): return datetime.fromisoformat(re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", s.replace("Z", "+00:00")))

def pendentes(posts, pubs, agora):
    """[(nome, roteiro)] ja no ar no YouTube e ainda fora do Instagram, do mais antigo pro mais novo."""
    legendas = [(p.get("caption") or "").casefold() for p in posts]; no_ar = {}
    for x in pubs:
        if x["id"].startswith("3d-"):
            t = quando(x["publicado_em"])
            if agora - timedelta(days=DIAS) <= t <= agora: no_ar[x["id"]] = t
    out = []
    for f in B.glob("*.json"):
        c = json.loads(f.read_text(encoding="utf-8"))
        if isinstance(c, dict) and c.get("id") in no_ar and not any(re.search(re.escape(c["titulo"].casefold()) + r"(?!\w)", l) for l in legendas):
            out.append((no_ar[c["id"]], f.stem, c))
    return [(n, c) for _, n, c in sorted(out, key=lambda z: (z[0], z[1]))]

def legenda(c, credito):
    tag = re.sub(r"\W", "", c["tema"].casefold())
    return "\n\n".join(x for x in [c["titulo_youtube"], c["descricao"], "👇 " + c["comentario_fixado"], "Segue pra não perder: aqui a criatura é você.",
        "🎵 " + credito.strip() if credito.strip() else "", f"#{tag} #folclorebrasileiro #lendasbrasileiras #animacao3d #folclore"] if x)[:2150]

def main():
    tk, ig = os.environ.get("IG_ACCESS_TOKEN", "").strip(), os.environ.get("IG_USER_ID", "").strip()
    if not tk or not ig: print("Instagram ainda nao configurado: nada a fazer"); return 0
    r = requests.get(f"{instagram.GRAPH}/{ig}", params={"fields": "username", "access_token": tk}, timeout=30)
    if r.status_code != 200: print("::error::chave do Instagram recusada:", instagram._erro(r)); return 1
    if r.json().get("username") != CONTA: print("::error::o IG_USER_ID e de outra conta:", r.json().get("username")); return 1
    r = requests.get(f"{instagram.GRAPH}/{ig}/media", params={"fields": "caption,timestamp", "limit": 100, "access_token": tk}, timeout=30)
    if r.status_code != 200: print("::error::nao li os posts da conta:", instagram._erro(r)); return 1
    posts = r.json().get("data", []); agora = datetime.now(timezone.utc)
    fila = pendentes(posts, json.loads((B.parent / "state" / "publicados.json").read_text(encoding="utf-8")), agora)
    print("na fila:", [n for n, _ in fila])
    if not fila: return 0
    if posts and agora - max(quando(p["timestamp"]) for p in posts) < timedelta(hours=FOLGA_H): print(f"ja teve post ha menos de {FOLGA_H} h"); return 0
    nome, c = fila[0]; d = Path("prontos"); d.mkdir(exist_ok=True)
    subprocess.run(["gh", "release", "download", "prontos3d", "-p", nome + ".*", "-D", str(d), "--clobber"], check=True)
    cr = d / f"{nome}.txt"; leg = legenda(c, cr.read_text(encoding="utf-8") if cr.exists() else ""); print(leg)
    if "--ver" in sys.argv: return 0
    print("postado:", instagram.postar_reel(tk, ig, d / f"{nome}.mp4", leg, BAIXAR + nome + ".jpg")); return 0

if __name__ == "__main__": sys.exit(main())
