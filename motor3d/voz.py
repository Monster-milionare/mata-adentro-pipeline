"""Etapa 1: narracao (edge-tts) + tempo de cada palavra -> motor3d/saida/<nome>/voz.wav e tempos.json"""
import asyncio, json, subprocess, sys
from pathlib import Path
import edge_tts
B = Path(__file__).resolve().parent; sys.path.insert(0, str(B.parent))
import voz_ia
nome = sys.argv[1]
R = json.loads((B / f"{nome}.json").read_text(encoding="utf-8"))
S = B / "saida" / nome; S.mkdir(parents=True, exist_ok=True)

async def fala(txt, arq, voz):
    for k in range(4):
        pal = []
        try:
            c = edge_tts.Communicate(txt, voz, rate=R["ritmo"], pitch=R["tom"], boundary="WordBoundary")
            with open(arq, "wb") as f:
                async for x in c.stream():
                    if x["type"] == "audio": f.write(x["data"])
                    elif x["type"] == "WordBoundary": pal.append([x["text"], x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7])
            if pal: return pal
        except Exception as e: print("falhou:", voz, str(e)[:90])
        await asyncio.sleep(2 + 3 * k)
    return None


def gravar(voz):      # a MESMA voz no video inteiro
    t, falas, ent = 0.15, [], []
    for i, f in enumerate(R["falas"]):
        a = S / f"f{i}.mp3"; p = voz_ia.falar(f["texto"], voz[3:], a) if voz.startswith("ia:") else asyncio.run(fala(f["texto"], a, voz))
        if not p: return None
        fim = max(x[2] for x in p) + 0.10
        falas.append({"id": f["id"], "texto": f["texto"], "ini": round(t, 3), "fim": round(t + fim, 3), "palavras": [[w, round(t + x, 3), round(t + y, 3)] for w, x, y in p]})
        ent.append((a, t, fim)); t += fim + f.get("pausa", 0.12)
    return t, falas, ent


# voz propria do canal (vozes_ia/): contador ou contadora, conforme o genero da voz escolhida no roteiro; as do edge-tts ficam de reserva
PROPRIA = "narradora_ma" if any(x in R["voz"] for x in ("Francisca", "Thalita")) else "narrador_ma"
for voz in dict.fromkeys([*(["ia:" + PROPRIA] if voz_ia.tem(PROPRIA) else []), R["voz"], "pt-BR-AntonioNeural", "pt-BR-FranciscaNeural", "pt-BR-ThalitaMultilingualNeural"]):
    g = gravar(voz)
    if g: print("voz:", voz); break
else: raise SystemExit("sem voz")
t, falas, ent = g
total = round(t + 1.0, 3)
cmd = ["ffmpeg", "-y", "-v", "error"]; fl = ""
for i, (a, ini, d) in enumerate(ent):
    cmd += ["-i", str(a)]; fl += f"[{i}]atrim=0:{d:.3f},afade=t=out:st={d-.05:.3f}:d=0.05,adelay={int(ini*1000)}:all=1[a{i}];"
fl += "".join(f"[a{i}]" for i in range(len(ent))) + f"amix={len(ent)}:normalize=0,apad=whole_dur={total},loudnorm=I=-16:TP=-1.5,aresample=48000[o]"
subprocess.run(cmd + ["-filter_complex", fl, "-map", "[o]", "-t", str(total), "-ac", "1", str(S / "voz.wav")], check=True)
for a, *_ in ent: a.unlink()
(S / "tempos.json").write_text(json.dumps({"total": total, "falas": falas}, ensure_ascii=False, indent=1), encoding="utf-8")
print(total, [(f["id"], f["ini"], f["fim"]) for f in falas])
