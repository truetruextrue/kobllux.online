#!/usr/bin/env python3
import base64, json, os, shutil
BASE = os.path.expanduser("~/workspace/your_files/giro_zip_veeb_2026-12-31")
DESTS = {"publico": "nos/43-zip-veeb-motores",
         "privado": "inbox/2026-12-31-zip-veeb-motores"}
EXCLUDE_DIRS = {"publicacao_stage"}
EXCLUDE_FILES = {"publicacao.log.json"}
files = []
for dp, dns, fns in os.walk(BASE):
    dns[:] = [d for d in dns if d not in EXCLUDE_DIRS]
    for f in sorted(fns):
        if f in EXCLUDE_FILES: continue
        full = os.path.join(dp, f)
        rel = os.path.relpath(full, BASE)
        data = open(full, "rb").read()
        try:
            data.decode("utf-8"); out, b64 = data, False
        except UnicodeDecodeError:
            out, b64 = base64.b64encode(data), True
        files.append((rel + (".b64" if b64 else ""), out))
files.sort()
print("arquivos", len(files), "bytes", sum(len(d) for _, d in files))
for lado, prefix in DESTS.items():
    stage = os.path.join(BASE, "publicacao_stage", lado)
    if os.path.isdir(stage): shutil.rmtree(stage)
    batches, cur, cur_bytes = [], [], 0
    for rel, data in files:
        dest = os.path.join(stage, prefix, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "wb").write(data)
        path = f"{prefix}/{rel}"
        if cur and cur_bytes + len(data) > 1_900_000:
            batches.append(cur); cur, cur_bytes = [], 0
        cur.append(path); cur_bytes += len(data)
    if cur: batches.append(cur)
    man_dir = os.path.join(BASE, "publicacao_stage", lado + "_manifests")
    os.makedirs(man_dir, exist_ok=True)
    for i, b in enumerate(batches, 1):
        open(os.path.join(man_dir, f"lote_{i:02d}.paths"), "wb").write(
            ("\0".join(b) + "\0").encode())
    print(lado, "lotes", len(batches), [len(b) for b in batches])
json.dump({"arquivos_por_lado": len(files),
           "bytes_por_lado": sum(len(d) for _, d in files)},
          open(os.path.join(BASE, "publicacao_stage", "resumo.json"), "w"))
