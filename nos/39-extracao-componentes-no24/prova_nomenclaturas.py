#!/usr/bin/env python3
"""Prova curta: lê a lista M do index_modular.html, concatena e confere o original."""
import re, json, hashlib, pathlib, sys
base = pathlib.Path(__file__).parent
html = (base / "index_modular.html").read_text(encoding="utf-8")
m = re.search(r"const M=\[(.*?)\];", html, re.S)
paths = re.findall(r'"([^"]+)"', m.group(1))
buf = b"".join((base / p).read_bytes() for p in paths)
sha = hashlib.sha256(buf).hexdigest()
print(f"modulos={len(paths)} bytes={len(buf)} esperado=640254")
print(f"sha256={sha}")
ok = len(paths) == 99 and len(buf) == 640254 and sha == "5d5b80c7f6a27bcdb2be5d53a4f354719a6772ff25f5888517866a4de0cd6e6a"
print("IDENTICO" if ok else "DIFERENTE")
sys.exit(0 if ok else 1)
