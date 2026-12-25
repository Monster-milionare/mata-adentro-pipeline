"""python motor3d/agendar.py: agenda no YouTube os episodios 3D prontos nos 2 horarios de hoje (o 2D so cobre o que sobrar)."""
import json, subprocess, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
B = Path(__file__).resolve().parent; sys.path[:0] = [str(B.parent), str(B)]
import fila, programador as pg
agora = datetime.now(timezone.utc); hoje = agora.astimezone(pg.BRT).date(); ag = pg._ler(pg.AGENDA, {})
if ag.get("data") != hoje.isoformat(): ag = {"data": hoje.isoformat(), "shorts": [], "longo": None}
F = fila.prontos(); print("prontos:", F); erro = 0
horas = pg.horas_do_dia(hoje)
for i in pg.indices_3d(hoje, horas):
    h, m = horas[i]
    q = datetime(hoje.year, hoje.month, hoje.day, h, m, tzinfo=pg.BRT).astimezone(timezone.utc); pubs = {x["id"] for x in pg._ler(pg.PUB, [])}
    ja = next((s for s in ag["shorts"] if s.get("slot") == i), None)
    if (ja and ja["id"] in pubs) or q < agora + timedelta(minutes=20) or not F: continue
    id_, nome = F.pop(0); iso = q.strftime("%Y-%m-%dT%H:%M:%SZ"); d = Path("prontos"); d.mkdir(exist_ok=True)
    subprocess.run(["gh", "release", "download", "prontos3d", "-p", nome + ".*", "-D", str(d), "--clobber"], check=True)
    c = d / f"{nome}.txt"; Path("creditos.txt").write_text(c.read_text(encoding="utf-8") if c.exists() else "", encoding="utf-8")
    r = subprocess.run([sys.executable, str(B / "publicar.py"), nome, str(d / f"{nome}.mp4"), str(d / f"{nome}.jpg"), iso])
    if r.returncode: erro = 1; continue
    ag["shorts"] = sorted([s for s in ag["shorts"] if s.get("slot") != i] + [{"slot": i, "id": id_, "motor": "3d", "publicar_em": iso}], key=lambda s: s["publicar_em"]); pg.AGENDA.write_text(json.dumps(ag, ensure_ascii=False, indent=1), encoding="utf-8")
sys.exit(erro)
