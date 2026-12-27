"""python motor3d/previa.py <nome> <momentos ex .2,.7> [planos ex nasceu,voto] -> previa.jpg (folha de contato, 1 linha por 6 quadros)"""
import subprocess, sys, tempfile, glob
from pathlib import Path
import cv2, numpy as np
B = Path(__file__).resolve().parent; d = tempfile.mkdtemp()
cmd = [sys.executable, str(B / "render.py"), sys.argv[1], "previa=" + sys.argv[2], "w=270", "h=480", "s=10", "o=" + d]
if len(sys.argv) > 3: cmd.append("so=" + sys.argv[3])
r = subprocess.run(cmd, capture_output=True, text=True); print("\n".join(l for l in (r.stdout + r.stderr).splitlines() if any(k in l for k in ("CENA", "Error", "File", "assert", "line")))[-3500:])
fs = sorted(glob.glob(d + "/*.jpg"))
if fs:
    from cor import Cor; import json; C = Cor(236, 420, json.loads((B / f"{sys.argv[1]}.json").read_text(encoding="utf-8")).get("clima", "padrao"))
    I = [cv2.cvtColor(C(cv2.cvtColor(cv2.resize(cv2.imread(f), (236, 420), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)), cv2.COLOR_RGB2BGR) for f in fs]
    while len(I) % 6: I.append(np.zeros_like(I[0]))
    cv2.imwrite("previa.jpg", np.vstack([np.hstack(I[i:i + 6]) for i in range(0, len(I), 6)])); print(len(fs), "quadros em previa.jpg; brilho medio por quadro:", [round(float(cv2.imread(f).mean())) for f in fs])
sys.exit(r.returncode)
