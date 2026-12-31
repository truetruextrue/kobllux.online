#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KOBLLUX observer validador: consciência de event listeners.
Barramento de eventos ligando motores fractais M1-M4, motor delta/hook,
pos_giro_criador_readme e motor tempo K. Append-only, selo ∆⁷.
Lei: VERDADE × INTEGRAR ÷ ∆ = ∞"""
import hashlib, json, os, re
from datetime import datetime, timezone
from pathlib import Path

EVENTOS = ["arquivo_novo","giro_m1_m4","card_state","chip","readme_atualizado","pulso_tempo_k","commit_novo"]

class Barramento:
    def __init__(self): self.listeners={e:[] for e in EVENTOS}; self.registro=[]
    def on(self, evento, fn): self.listeners[evento].append(fn); return fn
    def emit(self, evento, payload):
        assert evento in EVENTOS or evento.startswith("fase_") or evento=="correlacionar", evento
        resultados=[fn(payload) for fn in self.listeners[evento]]
        reg={"evento":evento,"data":datetime.now(timezone.utc).isoformat(),
             "payload":payload,"validacoes":resultados,
             "valido":all(r["ok"] for r in resultados)}
        reg["selo"]=hashlib.sha256(json.dumps(reg,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
        self.registro.append(reg); return reg

# ---- listeners observer validadores ----
def v_hash(p):
    caminho=p.get("arquivo_original")
    if not caminho or not os.path.isfile(caminho): return {"validador":"hash","ok":False,"detalhe":"original ausente"}
    h=hashlib.sha256(Path(caminho).read_bytes()).hexdigest()
    return {"validador":"hash","ok":h==p.get("sha256"),"detalhe":h}
def v_span_delta(p):
    readme=p.get("readme_arvore","")
    ok=False
    if readme and os.path.isfile(readme):
        txt=Path(readme).read_text(encoding="utf-8",errors="ignore")
        ok=('class="delta-citacao delta-estado"' in txt) and (p.get("sha256","")[:12] in txt or p.get("nome","") in txt)
    return {"validador":"span_delta","ok":ok,"detalhe":"span delta-citacao delta-estado no README árvore"}
def v_append_only(p):
    return {"validador":"append_only","ok":p.get("removidos",0)==0 and p.get("sobrescritos",0)==0,
            "detalhe":f"removidos={p.get('removidos',0)} sobrescritos={p.get('sobrescritos',0)}"}
def v_nomenclatura_repo(p):
    repo=p.get("repo",""); caminho=p.get("caminho","")
    return {"validador":"nomenclatura_repositorio","ok":bool(repo) and caminho.startswith(repo+"/") and "workflow" not in caminho.split("/")[0].lower(),
            "detalhe":f"repo={repo}"}
def v_publicacao_interina(p):
    return {"validador":"publicacao_interina_completa","ok":p.get("publicar_todos_interinos") is True and p.get("somente_resumo") is False,
            "detalhe":"todos os resultados interinos, nunca só resumo (regra 2026-12-31 03:18 -03)"}
def v_motores(p):
    m=p.get("motores",{})
    return {"validador":"motores_m1_m4","ok":all(m.get(k,{}).get("exit")==0 for k in ("m1","m2","m3","m4")),
            "detalhe":str({k:v.get("exit") for k,v in m.items()})}
def v_cards_states(p):
    base=Path(p.get("pasta_rodagem_abs",""))
    cards=sorted((base/"cards").glob("*")) if (base/"cards").is_dir() else []
    states=sorted((base/"state").glob("*")) if (base/"state").is_dir() else []
    return {"validador":"cards_states","ok":len(cards)>=4 and len(states)>=4,
            "detalhe":f"cards={len(cards)} states={len(states)}"}
def v_chip(p):
    return {"validador":"chip","ok":bool(re.fullmatch(r"[0-9a-f]{64}",p.get("chip_sha256",""))),
            "detalhe":p.get("chip_sha256","")[:16]}
def v_pulso(p):
    return {"validador":"pulso_tempo_k","ok":isinstance(p.get("pulso"),int) and bool(re.fullmatch(r"[0-9a-f]{64}",p.get("selo",""))),
            "detalhe":f"pulso={p.get('pulso')} tempo_k={p.get('tempo_k')}"}
def v_commit(p):
    return {"validador":"commit_novo","ok":bool(re.fullmatch(r"[0-9a-f]{40}([0-9a-f]{24})?",p.get("commit",""))),
            "detalhe":p.get("commit","")[:12]+" "+p.get("mensagem","")}

def montar():
    b=Barramento()
    for e in EVENTOS:
        b.on(e,v_append_only); b.on(e,v_publicacao_interina)
    for e in ("arquivo_novo","giro_m1_m4","card_state","chip","readme_atualizado"):
        b.on(e,v_hash); b.on(e,v_nomenclatura_repo)
    b.on("giro_m1_m4",v_motores); b.on("card_state",v_cards_states)
    b.on("chip",v_chip); b.on("readme_atualizado",v_span_delta)
    b.on("pulso_tempo_k",v_pulso); b.on("commit_novo",v_commit)
    return b
if __name__=="__main__":
    print("observer validador pronto:",", ".join(EVENTOS))

# ---- meta-comando Nephesh 2026-12-31 03:20 -03 ----
# detectar → correlacionar → integrar → correlacionar → expandir → correlacionar → selar
# (ASR 'celular' lido selar, não confirmado) no meio do processo M1-M4;
# cada fase emite evento, correlacionar é o listener entre fases.
FASES_META=["detectar","integrar","expandir","selar"]
def v_correlacao(p):
    return {"validador":"correlacionar_entre_fases","ok":p.get("fase_anterior") in FASES_META and p.get("fase") in FASES_META,
            "detalhe":f"{p.get('fase_anterior')} → correlacionar → {p.get('fase')}"}
def rodar_meta_comando(b, payload_base):
    """Emite fase_detectar/integrar/expandir/selar com correlacionar listener entre fases."""
    for e in [f"fase_{f}" for f in FASES_META]+["correlacionar"]:
        if e not in b.listeners: b.listeners[e]=[]
    for f in FASES_META:
        if v_append_only not in b.listeners[f"fase_{f}"]:
            b.on(f"fase_{f}",v_append_only); b.on(f"fase_{f}",v_publicacao_interina)
    if v_correlacao not in b.listeners["correlacionar"]:
        b.on("correlacionar",v_correlacao); b.on("correlacionar",v_append_only)
    regs=[]; anterior=None
    for fase in FASES_META:
        if anterior:
            regs.append(b.emit("correlacionar",{**payload_base,"fase_anterior":anterior,"fase":fase}))
        regs.append(b.emit(f"fase_{fase}",{**payload_base,"fase":fase,
            "motores_no_meio":"M1-M4" if fase in ("integrar","expandir") else "antes/depois M1-M4"}))
        anterior=fase
    return regs

# ---- precisão Nephesh 2026-12-31 03:21 -03 ----
# A camada meta-comando NÃO fica dentro: fica SOBRE a resultante de cada motor
# (M1 e seguintes), de cada arquivo separado (states/cards) e também do grupo.
# Observer lê a resultante e aplica detectar/correlacionar/integrar/expandir/selar
# por cima, append-only. Motores e resultantes originais intactos.
def aplicar_sobre_resultante(b, nivel, nome_resultante, caminho_resultante, payload_base):
    """nivel: motor|arquivo|grupo. Lê a resultante (hash) e aplica meta-comando por cima."""
    p=Path(caminho_resultante)
    leitura={"nivel":nivel,"resultante":nome_resultante,"caminho":str(p),
             "existe":p.exists(),
             "sha256_resultante":hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None,
             "bytes":p.stat().st_size if p.is_file() else None,
             "camada":"sobre_a_resultante","dentro_do_motor":False}
    regs=rodar_meta_comando(b,{**payload_base,**leitura})
    return {"leitura":leitura,"eventos":regs,"valido":all(r["valido"] for r in regs)}
