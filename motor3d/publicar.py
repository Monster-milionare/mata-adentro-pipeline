"""python publicar.py <nome> <video.mp4> <capa.jpg> [ISO UTC]: YouTube (+ Instagram se configurado) e registra no state/"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
B = Path(__file__).resolve().parent; sys.path.insert(0, str(B.parent))
import publish, upload
nome, video, capa = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]); quando = (sys.argv[4] if len(sys.argv) > 4 else "").strip() or None
capa = (B / f"{nome}_capa.jpg") if (B / f"{nome}_capa.jpg").exists() else capa
c = json.loads((B / f"{nome}.json").read_text(encoding="utf-8")); c["formato"] = "nasceu3d"
if any(d["id"] == c["id"] for d in publish._ler(publish.PUB, [])): raise SystemExit("ja publicado: " + c["id"])
cr = Path("creditos.txt"); cr = cr.read_text(encoding="utf-8").strip() if cr.exists() else ""
import re as _re; TAGS = "#" + _re.sub(r"\W", "", str(c.get("tema") or (c.get("tags") or ["folclore"])[0]).casefold()) + " #folclorebrasileiro #lendasbrasileiras #animacao3d #shorts"; TAGS_IG = TAGS.replace("#shorts", "#reels")
desc = f"{c['comentario_fixado']}\n\n{c['descricao']}\n\nSe inscreva no Mata Adentro: as lendas do Brasil, do lado de dentro.\n\nAnimação 3D original. Dramatização baseada no folclore brasileiro; as versões das lendas variam de região para região.{chr(10)*2 + 'Música:' + chr(10) + cr if cr else ''}\n\n{TAGS}"
vid = upload.upload_video(video, c["titulo_youtube"][:92] + " #shorts", desc, c["tags"] + ["shorts"], quando, True); print("YouTube OK: https://youtube.com/shorts/" + vid, flush=True)
try: upload.set_thumbnail(vid, capa); print("capa ok")
except Exception as e: print("capa pulada:", str(e)[:120])
ig = None
if not quando:
    import instagram
    ig = instagram.postar(video, f"{c['titulo']} 🔥\n\n{c['comentario_fixado']}\n\nSegue @mataadentrobr pra mais lendas do Brasil!\n\n{TAGS_IG}")
publish.registrar(c, vid, "3d", quando or datetime.now(timezone.utc).isoformat(timespec="seconds"), ig, agendado=bool(quando))
