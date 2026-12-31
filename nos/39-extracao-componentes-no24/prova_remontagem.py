#!/usr/bin/env python3
"""Prova local: concatena as 99 regiões na ordem do índice e confere bytes+sha256."""
import json, hashlib, pathlib, sys
base = pathlib.Path(__file__).parent
d = json.loads((base / "INDICE_COMPONENTES.json").read_text(encoding="utf-8"))
regs = sorted([c for c in d["componentes"] if c["camada"] == "região"], key=lambda c: c["inicio"])
buf = b"".join((base / c["arquivo"]).read_bytes() for c in regs)
sha = hashlib.sha256(buf).hexdigest()
esperado_bytes = d["original"]["bytes"]
esperado_sha = d["original"]["sha256"]
print(f"regioes={len(regs)} bytes={len(buf)} esperado={esperado_bytes}")
print(f"sha256={sha}")
print(f"esperado={esperado_sha}")
ok = len(buf) == esperado_bytes and sha == esperado_sha
print("IDENTICO" if ok else "DIFERENTE")
sys.exit(0 if ok else 1)
