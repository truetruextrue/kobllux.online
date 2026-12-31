#!/usr/bin/env python3
"""Prova: evento real do checkpoint Metalux + pulso tempo K + commit head, validados pelo observer."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from observer_validador import montar, rodar_meta_comando
HOME=os.path.expanduser("~")
ckpt=f"{HOME}/workspace/your_files/metalux_todos_2026-12-31/checkpoint.jsonl"
linhas=open(ckpt,encoding="utf-8").read().splitlines()
ult=None
for l in reversed(linhas):
    d=json.loads(l)
    if d.get("tipo")=="texto" and all(d.get("motores",{}).get(k,{}).get("exit")==0 for k in ("m1","m2","m3","m4")):
        ult=d; break
base={"nome":ult["nome"],"caminho":ult["caminho"],"repo":ult["repo"],"sha256":ult["sha256"],
 "arquivo_original":f"{HOME}/workspace/github/{ult['caminho']}",
 "pasta_rodagem_abs":f"{HOME}/workspace/your_files/metalux_todos_2026-12-31/{ult['pasta_rodagem']}",
 "readme_arvore":f"{HOME}/workspace/your_files/metalux_todos_2026-12-31/README_ARVORE_DELTA.md",
 "motores":ult["motores"],"chip_sha256":ult.get("chip_sha256",""),
 "removidos":0,"sobrescritos":0,"publicar_todos_interinos":True,"somente_resumo":False}
b=montar(); regs=[]
for ev in ["arquivo_novo","giro_m1_m4","card_state","chip","readme_atualizado"]:
    regs.append(b.emit(ev,dict(base)))
regs+=rodar_meta_comando(b,dict(base))
ledger=f"{HOME}/workspace/goals/fractal-tempo-k-motor-guard/files/motor_fractal_tempo_k/tempo_k.jsonl"
pulso=json.loads(open(ledger,encoding="utf-8").read().splitlines()[-1])
regs.append(b.emit("pulso_tempo_k",{**base,**pulso,"guarda":"15min inalterada"}))
regs.append(b.emit("commit_novo",{**base,"commit":"2ee5c7160d28f54db741aab4b2308b5cb82f360cf929eceb4516d61fdadc385c",
 "mensagem":"Nó 37 motor delta repo validacao append only","repo_publico":"truetruextrue/kobllux.online"}))
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"eventos","prova_evento_real.json")
json.dump({"checkpoint_total":len(linhas),"arquivo":ult["caminho"],"pulso_tempo_k":pulso,"eventos":regs},
          open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
for r in regs:
    print(r["evento"], "VALIDO" if r["valido"] else "FALHOU",
          [(v["validador"],v["ok"]) for v in r["validacoes"] if not v["ok"]])
print("total",len(regs),"validos",sum(r["valido"] for r in regs),"pulso",pulso["pulso"],"checkpoint",len(linhas))
