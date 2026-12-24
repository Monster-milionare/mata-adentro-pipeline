"""python render.py <nome> quadros=ini-fim|lista [w= h= s= o=]   |   previa=1: 2 quadros por plano"""
import importlib, json, sys, time
from pathlib import Path
B = Path(__file__).resolve().parent; sys.path.insert(0, str(B))
import warnings; warnings.filterwarnings("ignore")
import bpy, base
FPS = 24
nome = sys.argv[1]; A = dict(a.split("=") for a in sys.argv[2:])
R = json.loads((B / f"{nome}.json").read_text(encoding="utf-8")); T = json.loads((B / "saida" / nome / "tempos.json").read_text(encoding="utf-8"))
C = importlib.import_module("cena_" + R["cena"]); P = [(n, round(a * FPS), round(b * FPS)) for n, a, b in C.planos(T)]
W, H, S = int(A.get("w", 720)), int(A.get("h", 1280)), int(A.get("s", 14)); saida = Path(A.get("o", "q/")); saida.mkdir(parents=True, exist_ok=True)
so = A.get("so", "").split(",") if A.get("so") else None
if A.get("previa"): alvo = [a + int((b - a) * u) for n, a, b in P if not so or n in so for u in map(float, A["previa"].split(","))]
elif "-" in A["quadros"]: x, y = map(int, A["quadros"].split("-")); alvo = list(range(x, y))
else: alvo = [int(x) for x in A["quadros"].split(",")]
def config():
    sc = bpy.context.scene; r = sc.render; r.engine = "CYCLES"; c = sc.cycles; c.device = "CPU"; c.samples = S; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"
    c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 0; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 2; c.use_light_tree = True
    r.resolution_x, r.resolution_y, r.fps = W, H, FPS; r.use_persistent_data = True; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 94; sc.view_settings.view_transform = A.get("vt", "Khronos PBR Neutral"); sc.view_settings.exposure = float(A.get("exp", .9))
for n, a, b in P:
    meus = [f for f in alvo if a <= f < b]
    if not meus: continue
    t0 = time.time(); base.limpar(); config(); anim = C.CENAS[n]((b - a) / FPS); print("CENA", n, a, b, f"montada em {time.time()-t0:.1f}s", flush=True); t1 = time.time()
    for f in meus:
        bpy.context.scene.frame_set(f); anim((f - a) / FPS, (f - a) / max(1, b - a - 1)); bpy.context.scene.render.filepath = str((saida / f"{f:05d}.jpg").resolve()); bpy.ops.render.render(write_still=True)
    print(f"  {len(meus)} quadros, {(time.time()-t1)/len(meus):.1f}s cada", flush=True)
