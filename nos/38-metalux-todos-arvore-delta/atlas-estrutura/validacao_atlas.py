#!/usr/bin/env python3
"""Observer validador da camada Atlas: contagens, spans únicos, réguas separadas."""
import json, collections
from pathlib import Path
OUT=Path.home()/"workspace/your_files/atlas_estrutura_2026-12-31"
idx=json.loads((OUT/"indice_atlas_v2.json").read_text(encoding="utf-8"))
chips=list((OUT/"chips_atlas").rglob("*.chip.atlas.json"))
ascii_=list((OUT/"chips_atlas").rglob("*.chip.atlas.ascii.txt"))
bits=list((OUT/"chips_atlas").rglob("*.chip.atlas.bits.txt"))
niveis=collections.Counter(); arqs=collections.Counter(); erros=[]
for c in chips:
    d=json.loads(c.read_text(encoding="utf-8")); niveis[d["nivel"]]+=1
    arqs[d["classificacao_no"]["arquetipo"]]+=1
    ea=d["estrutura_atlas"]
    if ea["reguas_misturadas"] is not False: erros.append(str(c))
    if ea["regua_cadial"]["hz"]!=768 or ea["regua_firmware"]["hz"]!=594: erros.append(str(c))
    if ea["regua_cadial"]["opcode"]!="0x00" or ea["regua_firmware"]["opcode"]!="0x00": erros.append(str(c))
    if d["camada"]!="sobre_a_resultante" or d["dentro_do_motor"]: erros.append(str(c))
prova={"chips_json":len(chips),"chips_ascii":len(ascii_),"chips_bits":len(bits),
 "niveis":dict(niveis),"por_arquetipo":dict(arqs.most_common()),
 "spans":idx["spans_delta"],"ids_unicos":idx["ids_unicos"],"erros":erros[:10],
 "ok":not erros and idx["spans_delta"]==idx["ids_unicos"]==8240}
(OUT/"prova_validacao_atlas.json").write_text(json.dumps(prova,ensure_ascii=False,indent=1),encoding="utf-8")
print(json.dumps(prova,ensure_ascii=False))
