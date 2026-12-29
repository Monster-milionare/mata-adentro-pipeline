"""python motor3d/fila.py -> precisa=true|false: ainda falta episodio 3D pronto? (estoque alvo: 4; era 6 com 3 por dia)"""
import json, subprocess
from pathlib import Path
B = Path(__file__).resolve().parent
def ler(p, d):
    try: return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception: return d
def prontos():
    r = subprocess.run(["gh", "release", "view", "prontos3d", "--json", "assets", "-q", ".assets[].name"], capture_output=True, text=True)
    pub = {x["id"] for x in ler(B.parent / "state" / "publicados.json", [])}; out = []
    for a in r.stdout.split():
        if a.endswith(".mp4"):
            c = ler(B / (a[:-4] + ".json"), {})
            if c.get("id") and c["id"] not in pub: out.append((c["id"], a[:-4]))
    return sorted(out)
if __name__ == "__main__":
    p = prontos(); print("precisa=" + ("true" if len(p) < 4 else "false"))
