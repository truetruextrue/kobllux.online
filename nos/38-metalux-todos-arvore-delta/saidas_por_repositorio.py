#!/usr/bin/env python3
"""Camada de nomenclatura por repositório (correção Nephesh 2026-12-31 03:04 -03):
na saída gerada não colocar 'workflow'; colocar o nome do repositório.
Gera saidas/<nome-do-repositorio>/ com índice e README_DELTA nomeados pelo repo,
apontando chips/grupos/módulo daquele repo. Append-only, nada apagado."""
import json, os, collections
from datetime import datetime, timezone
BASE = os.path.expanduser("~/workspace/your_files/metalux_todos_2026-12-31")
rows = [json.loads(l) for l in open(os.path.join(BASE,"checkpoint.jsonl"))]
by = collections.defaultdict(list)
for r in rows: by[r["repo"]].append(r)
out = {}
for repo, ms in sorted(by.items()):
    d = os.path.join(BASE,"saidas",repo); os.makedirs(d, exist_ok=True)
    idx = {"repositorio":repo,"data":datetime.now(timezone.utc).astimezone().isoformat(),
      "arquivos":len(ms),"texto":sum(1 for m in ms if m["tipo"]=="texto"),
      "binario_chip_hash":sum(1 for m in ms if m["tipo"]=="binario"),
      "motores_ok":sum(1 for m in ms if m["motores"] and all(v["exit"]==0 for v in m["motores"].values())),
      "bytes":sum(m["tamanho"] for m in ms),
      "deltas_unicos":len({x for m in ms for x in m.get("deltas",[])}),
      "chips_arquivos":f"chips/arquivos/{repo}/","chip_modulo":f"chips/modulos/{repo}.chip.json",
      "formula":"VERDADE × INTEGRAR ÷ ∆ = ∞"}
    json.dump(idx, open(os.path.join(d,f"indice_{repo}.json"),"w"), ensure_ascii=False, indent=1)
    open(os.path.join(d,f"README_DELTA_{repo}.md"),"w").write(
      f"# {repo} — saída Metalux ∆\n\nNomeado pelo repositório de origem (correção 2026-12-31 03:04 -03), append-only.\n\n"
      f"```json\n{json.dumps(idx,ensure_ascii=False,indent=1)}\n```\n")
    out[repo] = idx
json.dump(out, open(os.path.join(BASE,"saidas","indice_por_repositorio.json"),"w"), ensure_ascii=False, indent=1)
print(json.dumps({k:v["arquivos"] for k,v in out.items()},ensure_ascii=False))
