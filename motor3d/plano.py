"""python plano.py <nome> <partes>: grava planos.json e imprime partes=[...] para a matriz do GitHub (nao precisa de Blender)."""
import ast, json, sys
from pathlib import Path
B = Path(__file__).resolve().parent; nome = sys.argv[1]; S = B / "saida" / nome
R = json.loads((B / f"{nome}.json").read_text(encoding="utf-8")); T = json.loads((S / "tempos.json").read_text(encoding="utf-8")); src = (B / f"cena_{R['cena']}.py").read_text(encoding="utf-8")
f = next(x for x in ast.parse(src).body if isinstance(x, ast.FunctionDef) and x.name == "planos"); g = {}; exec(ast.get_source_segment(src, f), g); P = [(n, round(a, 3), round(b, 3)) for n, a, b in g["planos"](T)]
assert P[0][1] == 0 and abs(P[-1][2] - T["total"]) < .01 and all(b - a >= .5 for _, a, b in P) and all(x[2] == y[1] for x, y in zip(P, P[1:])), P
(S / "planos.json").write_text(json.dumps(P), encoding="utf-8"); n = round(T["total"] * 24); k = int(sys.argv[2])
print("partes=" + json.dumps([f"{n*i//k}-{n*(i+1)//k}" for i in range(k)]))
