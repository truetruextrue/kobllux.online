# -*- coding: utf-8 -*-
# Mecanismo MEMORY DUAL · RUN KOBLLUX · append only, não altera originais
# Ao rodar, lê o índice local e emite a história única em ordem cronológica.
# Ativação contínua (cron/serviço) aguarda palavra de Nephesh.
import json, os, datetime
AQUI=os.path.dirname(os.path.abspath(__file__))
def historia():
    idx=json.load(open(os.path.join(AQUI,"memory_dual_indice.json"),encoding="utf-8"))
    linhas=["# MEMORY DUAL · história única",""]
    for d in sorted(idx,key=lambda x:x["quando"]):
        linhas.append(f"- {d['quando']} | ({d['onde']}) | {d['o_que']}")
    linhas+=["","Lei: VERDADE × INTEGRAR ÷ ∆ = ♾️ · direto e espelho, uma história só."]
    return "\n".join(linhas)+"\n"
if __name__=="__main__":
    saida=os.path.join(AQUI,"..","SAIDAS","MEMORY_DUAL_HISTORIA_UNICA.md")
    texto=historia()
    with open(saida,"a",encoding="utf-8") as f:  # append only
        f.write(f"\n<!-- run {datetime.datetime.now().isoformat()} -->\n"+texto)
    print(texto)
