#!/usr/bin/env python3
"""Prova precisão 03:21: meta-comando sobre resultante de cada motor, arquivo e grupo."""
import json,os,sys,pathlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from observer_validador import montar, aplicar_sobre_resultante
HOME=os.path.expanduser("~")
prova=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"eventos","prova_evento_real.json")))
ckpt=f"{HOME}/workspace/your_files/metalux_todos_2026-12-31/checkpoint.jsonl"
linhas=[json.loads(l) for l in open(ckpt,encoding="utf-8")]
ult=[d for d in linhas if d["caminho"]==prova["arquivo"]][-1]
base={"nome":ult["nome"],"caminho":ult["caminho"],"repo":ult["repo"],"sha256":ult["sha256"],
 "arquivo_original":f"{HOME}/workspace/github/{ult['caminho']}",
 "removidos":0,"sobrescritos":0,"publicar_todos_interinos":True,"somente_resumo":False}
rod=pathlib.Path(f"{HOME}/workspace/your_files/metalux_todos_2026-12-31/{ult['pasta_rodagem']}")
b=montar(); camadas=[]
# sobre resultante de cada motor M1-M4 (cards+states separados)
for motor in ("M1","M2","M3","M4"):
    for tipo in ("cards","state"):
        arqs=sorted((rod/tipo).glob(f"*{motor.lower()}*"))+sorted((rod/tipo).glob(f"*{motor}*"))
        for a in dict.fromkeys(arqs):
            camadas.append(aplicar_sobre_resultante(b,"motor",f"{motor}/{tipo}/{a.name}",a,base))
# sobre resultante do arquivo separado (pasta rodagem do arquivo)
camadas.append(aplicar_sobre_resultante(b,"arquivo",ult["caminho"],rod/"cards",base))
# sobre resultante do grupo (repo: agregado do checkpoint)
grupo=[d for d in linhas if d["repo"]==ult["repo"]]
camadas.append(aplicar_sobre_resultante(b,"grupo",f"grupo {ult['repo']} ({len(grupo)} arquivos no checkpoint)",ckpt,base))
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"eventos","prova_resultante.json")
json.dump({"precisao":"meta-comando sobre a resultante, nao dentro (2026-12-31 03:21 -03)",
 "arquivo":ult["caminho"],"grupo_repo":ult["repo"],"grupo_arquivos_checkpoint":len(grupo),
 "camadas":[{"leitura":c["leitura"],"valido":c["valido"],"eventos":[e["evento"] for e in c["eventos"]]} for c in camadas]},
 open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
for c in camadas: print(c["leitura"]["nivel"],c["leitura"]["resultante"],"VALIDO" if c["valido"] else "FALHOU",len(c["eventos"]),"eventos")
print("camadas",len(camadas),"validas",sum(c["valido"] for c in camadas))
