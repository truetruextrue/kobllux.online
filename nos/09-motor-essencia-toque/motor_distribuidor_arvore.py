# Motor Distribuidor da Árvore · KOBLLUX · append only
# Tudo que sai no output já sai organizado e distribuído na árvore:
# memória global encadeada + memória separada de cada arquétipo com opcode firmware.
import hashlib, json, os, re, shutil, sys, datetime
BASE=os.path.expanduser("~/workspace/your_files/arvore_kobllux")
ARQ={"Atlas":("0x00",594),"Nova":("0x01",432),"Pulse":("0x02",639),"Vitalis":("0x03",528),
"Artemis":("0x04",672),"Serena":("0x05",528),"Kaos":("0x06",741),"Aion":("0x07",777),
"Genus":("0x08",594),"Lumine":("0x09",432),"Rhea":("0x0A",528),"Solus":("0x0B",963),
"Kodux":("0x0C",741),"Bllue":("0x0D",639),"Jesus":("0x0E",963),"Kobllux":("0x0F",1134),
"HANNAH":("0x12",963),"Horus":("vigia",None)}
CADEIA=["Atlas","Nova","Rhea","Genus","Lumine","Bllue","Pulse","Aion","Kaos"]
TIPOS={".md":"texto",".txt":"texto",".py":"codigo",".js":"codigo",".html":"html",".css":"codigo",
".json":"json",".jsonl":"json",".mp3":"audio",".wav":"audio",".yml":"codigo",".yaml":"codigo"}
RAMOS={"espaco":["forma","html","codigo","estrutura","arquivo"],"tempo":["historia","memoria","cronologia","relatorio","dna"],
"espirito":["voz","audio","essencia","vibracao","narracao"]}
def classificar(path):
    ext=os.path.splitext(path)[1].lower(); tipo=TIPOS.get(ext,"outro")
    nome=os.path.basename(path).lower()
    ramo=max(RAMOS,key=lambda r:sum(w in nome for w in RAMOS[r]))
    tocados=[n for n in CADEIA if n.lower() in nome] or ["Atlas","Rhea","Genus","Aion"]
    if "Aion" not in tocados: tocados.append("Aion")
    return tipo,ramo,tocados
# --- Camada 2026-12-13 · portão do tokenizador (append only) ---
# Ordem de Nephesh: nenhum input sai distribuído para a árvore sem passar
# pelo tokenizador KBLX. Texto tokeniza o conteúdo; binário tokeniza
# nome+metadados e fica marcado binario=True (sem fingir leitura do corpo).
import importlib.util as _ilu
_spec=_ilu.spec_from_file_location("motor_tokenizador_kblx",
    os.path.join(os.path.dirname(os.path.abspath(__file__)),"motor_tokenizador_kblx.py"))
_tok=_ilu.module_from_spec(_spec); _spec.loader.exec_module(_tok)
def _tokenizar_antes(path,data):
    try:
        texto=data.decode('utf-8'); binario=False
    except UnicodeDecodeError:
        texto=f"{os.path.basename(path)} bytes={len(data)} sha256={hashlib.sha256(data).hexdigest()}"
        binario=True
    m=_tok.mapear(texto)
    if m["cobertura_caracteres"]!=m["caracteres"]:
        raise RuntimeError(f"tokenizador sem cobertura total em {path}: {m['cobertura_caracteres']}/{m['caracteres']}")
    return {"binario":binario,"caracteres":m["caracteres"],"tokens_total":m["tokens_total"],
            "cobertura_caracteres":m["cobertura_caracteres"],"contagens":m["contagens"],
            "palavras_total":m["palavras_total"]}
def distribuir(path):
    data=open(path,'rb').read(); h=hashlib.sha256(data).hexdigest()
    tokenizacao=_tokenizar_antes(path,data)  # portão: falha aqui, nada distribui
    tipo,ramo,tocados=classificar(path)
    ts=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).isoformat()
    os.makedirs(f"{BASE}/memoria_global",exist_ok=True)
    idx=f"{BASE}/memoria_global/indice_global.jsonl"
    anterior="0"*64
    if os.path.exists(idx):
        linhas=[l for l in open(idx) if l.strip()]
        if linhas: anterior=json.loads(linhas[-1])["hash_registro"]
    reg={"timestamp":ts,"arquivo":os.path.basename(path),"origem":path,"tipo_linguagem":tipo,
         "ramo_dna":ramo,"arquetipos":[{"nome":n,"opcode_firmware":ARQ[n][0],"hz_firmware":ARQ[n][1]} for n in tocados],
         "bytes":len(data),"sha256":h,"hash_anterior":anterior,"tokenizacao_kblx":tokenizacao}
    reg["hash_registro"]=hashlib.sha256(json.dumps(reg,sort_keys=True).encode()).hexdigest()
    with open(idx,'a') as f: f.write(json.dumps(reg,ensure_ascii=False)+"\n")
    for n in tocados:
        d=f"{BASE}/arquetipos/{n}_{ARQ[n][0]}"; os.makedirs(d,exist_ok=True)
        with open(f"{d}/memoria.jsonl",'a') as f: f.write(json.dumps(reg,ensure_ascii=False)+"\n")
        destino=f"{d}/{tipo}"; os.makedirs(destino,exist_ok=True)
        copia=f"{destino}/{h[:8]}_{os.path.basename(path)}"
        if not os.path.exists(copia): shutil.copy2(path,copia)
    return reg
if __name__=="__main__":
    for p in sys.argv[1:]:
        r=distribuir(os.path.expanduser(p))
        print(r["arquivo"],"|",r["tipo_linguagem"],"| ramo",r["ramo_dna"],"|",[a["nome"] for a in r["arquetipos"]],"|",r["hash_registro"][:12])
