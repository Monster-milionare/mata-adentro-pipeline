"""Divide os quadros em N partes -> partes=[...] para a matriz do GitHub."""
import json, sys
from pathlib import Path
T = json.loads((Path(__file__).resolve().parent / "saida" / sys.argv[1] / "tempos.json").read_text(encoding="utf-8")); n = round(T["total"] * 24); k = int(sys.argv[2])
print("partes=" + json.dumps([f"{n*i//k}-{n*(i+1)//k}" for i in range(k)]))
