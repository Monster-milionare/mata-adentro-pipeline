"""python motor3d/validar.py <nome>: trava de qualidade antes do render caro. Sai com erro se algo estiver errado."""
import json, re, subprocess, sys, tempfile, glob
from pathlib import Path
import cv2, numpy as np
B = Path(__file__).resolve().parent; nome = sys.argv[1]; E = []
R = json.loads((B / f"{nome}.json").read_text(encoding="utf-8"))
for k in ("id", "cena", "tema", "titulo", "titulo_youtube", "voz", "tom", "ritmo", "falas", "descricao", "comentario_fixado", "tags", "musica", "pergunta", "capa_texto", "sons"):
    if not R.get(k): E.append("falta o campo " + k)
if not re.fullmatch(r"[a-z0-9_]+", nome) or R.get("cena") != nome: E.append("nome do arquivo e campo cena devem ser iguais, so letras minusculas/numeros/_")
if len(R.get("titulo_youtube", "")) > 90: E.append("titulo_youtube com mais de 90 letras")
txt = " ".join(f["texto"] for f in R["falas"]); n = len(txt.split())
if not 65 <= n <= 105: E.append(f"roteiro com {n} palavras (use 65 a 105)")
if re.search(r"[\u2013\u2014#*@]|http", txt): E.append("fala com simbolo proibido (travessao, #, *, @, link)")
feitos = [json.loads(p.read_text(encoding="utf-8")) for p in B.glob("*.json") if p.stem != nome and p.name != "fila.json"]
if R["id"] in {x.get("id") for x in feitos}: E.append("id repetido")
if R["tema"] in {x.get("tema") for x in feitos}: E.append("tema ja usado: " + R["tema"])
if int(re.sub(r"\D", "", R["id"].split("-")[1]) or 0) >= 8:
    pg = R.get("pergunta") or ["", ""]; ult = R["falas"][-1]["texto"]
    if not (len(pg) == 2 and pg[0].startswith("A: ") and pg[1].startswith("B: ") and max(map(len, pg)) <= 17): E.append('pergunta tem que ser ["A: ...", "B: ..."], ate 14 letras cada')
    if not re.search(r"\bA ou B\b", ult): E.append('a ultima fala tem que apresentar as saidas e terminar com "Comenta A ou B."')
T = json.loads((B / "saida" / nome / "tempos.json").read_text(encoding="utf-8"))
if not 24 <= T["total"] <= 52: E.append(f"duracao {T['total']}s (use 24 a 52)")
r = subprocess.run([sys.executable, str(B / "plano.py"), nome, "4"], capture_output=True, text=True)
if r.returncode: E.append("planos(T) invalido: " + r.stderr[-300:])
else:
    P = [p[0] for p in json.loads((B / "saida" / nome / "planos.json").read_text())]
    if len(P) < 8: E.append(f"so {len(P)} planos (minimo 8)")
    for s in R["sons"]:
        if s["plano"] not in P: E.append("som em plano inexistente: " + s["plano"])
    d = tempfile.mkdtemp(); r = subprocess.run([sys.executable, str(B / "render.py"), nome, "previa=.03,.5,.97", "w=144", "h=256", "s=6", "o=" + d], capture_output=True, text=True)
    fs = sorted(glob.glob(d + "/*.jpg"))
    if r.returncode or len(fs) < 3 * len(P) - 3: E.append("render falhou: " + (r.stdout + r.stderr)[-700:])
    for f in fs:
        i = cv2.imread(f); m, s = float(i.mean()), float(i.std())
        if m < 14 or m > 205 or s < 9: E.append(f"quadro {Path(f).stem} ruim (brilho {m:.0f}, contraste {s:.0f})")
print("OK" if not E else "ERROS:\n- " + "\n- ".join(E)); sys.exit(bool(E))
