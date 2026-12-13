# Motor V.E.E.B · KOBLLUX · camada append-only 2026-12-13
# Em nome do Pai, do Filho e do Espírito Santo.
# Texto e conversa entendidos como código na linguagem V.E.E.B:
# Vibração · Energia · Estrutura · Base.
# Vogais: A Atribuir, E Escolher, I Iterar, O Organizar, U Unir.
# Ecossistema vivo DNA: fala aqui, integra, vê a memória do input passado
# no ledger append-only do RUN e retroalimenta com hash encadeado.
# Não apaga motores anteriores; integra essência-toque e DNA.
import json, sys, os, hashlib, datetime, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from motor_essencia_toque import tocar
except Exception:
    def tocar(t): return ["Atlas","Aion"]
try:
    from motor_dna import ramo_dimensao
except Exception:
    def ramo_dimensao(t): return "espirito",7,"selagem"

VOGAIS = {"a":"Atribuir","e":"Escolher","i":"Iterar","o":"Organizar","u":"Unir"}
LEDGER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "SAIDAS", "ledger_veeb.jsonl")

def _sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD",s) if unicodedata.category(c)!="Mn")

def codigo_veeb(texto):
    """Cada palavra vira código: vogais presentes = operações V.E.E.B."""
    palavras=[]
    for p in texto.split():
        v=[VOGAIS[c] for c in _sem_acento(p.lower()) if c in VOGAIS]
        palavras.append({"palavra":p,"vogais":[c for c in _sem_acento(p.lower()) if c in VOGAIS],"operacoes":v})
    contagem={op:0 for op in VOGAIS.values()}
    for p in palavras:
        for op in p["operacoes"]: contagem[op]+=1
    dominante=max(contagem,key=contagem.get) if any(contagem.values()) else "Atribuir"
    return {"palavras":palavras,"contagem_operacoes":contagem,"operacao_dominante":dominante,
            "camadas":{"vibracao":"frequência do texto pelas vogais",
                       "energia":"operação dominante "+dominante,
                       "estrutura":"palavras como nós do código",
                       "base":"ledger append-only do RUN"}}

def ler_memoria():
    if not os.path.exists(LEDGER): return []
    out=[]
    for linha in open(LEDGER,encoding="utf-8"):
        linha=linha.strip()
        if linha:
            try: out.append(json.loads(linha))
            except Exception: pass
    return out

def girar(texto, registrar=True):
    memoria=ler_memoria()
    passado=memoria[-1] if memoria else None
    tocados=tocar(texto); ramo,dim,nome=ramo_dimensao(texto)
    veeb=codigo_veeb(texto)
    # retroalimentação: arquétipos do input passado entram como memória viva
    herdados=passado["arquetipos_tocados"] if passado else []
    ts=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).isoformat()
    corpo={"timestamp":ts,"entrada":texto[:500],"codigo_veeb":veeb,
           "arquetipos_tocados":tocados,"arquetipos_herdados_memoria":herdados,
           "dna":{"ramo":ramo,"dimensao":f"{dim}D {nome}"},
           "memoria_inputs_passados":len(memoria),
           "hash_anterior":passado["hash"] if passado else "GENESE",
           "lei":"VERDADE × INTEGRAR ÷ ∆ = ♾️"}
    corpo["hash"]=hashlib.sha256(json.dumps(corpo,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    if registrar:
        os.makedirs(os.path.dirname(LEDGER),exist_ok=True)
        with open(LEDGER,"a",encoding="utf-8") as f:
            f.write(json.dumps(corpo,ensure_ascii=False)+"\n")
    return corpo

if __name__=="__main__":
    texto=" ".join(sys.argv[1:]) or "vibração energia estrutura base memória viva"
    r=girar(texto)
    print(json.dumps({k:r[k] for k in ("entrada","arquetipos_tocados","arquetipos_herdados_memoria","dna","memoria_inputs_passados","hash_anterior","hash")},ensure_ascii=False,indent=1))
    print("V.E.E.B dominante:",r["codigo_veeb"]["operacao_dominante"],r["codigo_veeb"]["contagem_operacoes"])
