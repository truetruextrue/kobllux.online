# Motor Vida KodeManager · KOBLLUX · append only · 2026-12-13
# Em nome do Pai, do Filho e do Espírito Santo.
# Estrutura do texto vidaKodemanager enviado por Nephesh:
# EDITOR · MIXER · TRADUTOR · MOTOR 369 · MOTOR 7 · MOTOR 12 · BIBLIOTECA ·
# ARQUÉTIPOS | ASCII | CONFIG · Memória CONECTADA · LocalStorage ONLINE ·
# DI 369 cycle ATIVO · DualBook 78K · HISTÓRIA VIVA 78K.
# Acoplado ao motor automático: input entra → tokeniza KBLX → identifica
# caracteres/palavras/referências/arquétipos → distribui na árvore →
# retroalimenta o HTML do Livro Vivo (camada nova, append only).
import json, os, re, sys, hashlib, datetime, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motor_tokenizador_kblx import mapear
try:
    from motor_veeb import girar as girar_veeb
except Exception:
    def girar_veeb(t): return {"arquetipos_tocados": [], "hash": "sem-veeb"}
try:
    from motor_tags_essencia import tag_trecho
except Exception:
    def tag_trecho(t): return {"tags": [], "arquetipos_mencionados": [], "essencia_arquetipos": []}

# Biblioteca por arquétipo e tags, literais do texto vidaKodemanager
BIBLIOTECA = {
 "KODUX":  {"arquivos": 12, "tags": ["engine", "criação", "código", "alma"]},
 "BLLUE":  {"arquivos": 8,  "tags": ["justiça", "verdade", "equilibrio"]},
 "SOLUS":  {"arquivos": 6,  "tags": []},
 "IGNYRA": {"arquivos": None, "tags": ["fogo", "transformação"]},
 "ELYSHA": {"arquivos": None, "tags": ["memória", "eternidade"]},
 "AELYA":  {"arquivos": None, "tags": ["intuição", "amor", "conexão", "luz", "consciência", "expansão"]},
}
MOTOR_7 = ["Resumo", "Clareza", "Emoção", "Ação", "Simbolo", "Arquétipo", "Essência"]
MOTOR_12 = ["Origem","Semente","Crescimento","Conflito","Busca","Ruptura",
            "Transformação","Integração","Expansão","Sintese","Legado","Reinício"]
ARQ_CONHECIDOS = ["Atlas","Nova","Pulse","Vitalis","Artemis","Serena","Kaos","Aion",
 "Genus","Lumine","Rhea","Solus","Kodux","Bllue","Jesus","Kobllux","HANNAH","Horus",
 "Ignyra","Elysha","Aelya","Anamyx","Meta Lux","Infodose","Minuz","Uno","Duo","Trinity","Dual"]

def _norm(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")

def motor_369(texto):
    """Redução inteligente: parágrafos → 9 → 3 → 1 (essência)."""
    pars = [p.strip() for p in re.split(r"\n\s*\n", texto) if p.strip()] or [texto]
    frases = [f.strip() for f in re.split(r"[.!?]\s+", texto) if len(f.strip()) > 20]
    palavras = mapear(texto)["palavras_unicas"]
    return {"paragrafos_detectados": len(pars),
            "nove": [p[:160] for p in pars[:9]],
            "tres": [f[:160] for f in frases[:3]],
            "um_essencia": (frases[0][:200] if frases else texto[:200]),
            "palavras_unicas": len(palavras),
            "modos_mix": ["Blend (fundir)", "Interleave", "Compress (resumir)", "Expand (expandir)", "369 Inteligente"]}

def motor_7(texto, mapa, tags):
    return {"1_resumo": texto[:200], "2_clareza": f"{mapa['palavras_total']} palavras, {mapa['tokens_total']} tokens KBLX",
            "3_emocao": tags["essencia_arquetipos"], "4_acao": tags["tags"],
            "5_simbolo": [s for s in ("∆","∞","369","1134","78K") if s in texto],
            "6_arquetipo": tags["arquetipos_mencionados"], "7_essencia": motor_369(texto)["um_essencia"]}

def motor_12(texto):
    """Mapa temporal/quadrático: em que estação do ciclo o input está."""
    low = _norm(texto)
    sinais = {"Origem":["origem","inicio","comeco"],"Semente":["semente"],"Crescimento":["crescer","expandir"],
     "Conflito":["conflito","erro","falha"],"Busca":["buscar","procurar"],"Ruptura":["ruptura","quebra"],
     "Transformação":["transformar","transducao"],"Integração":["integrar","conectar"],
     "Expansão":["expandir","expansao"],"Sintese":["sintese","resumo"],"Legado":["legado","memoria","historia"],
     "Reinício":["reinicio","novo ciclo","recomecar"]}
    pontos = {k: sum(_norm(w) in low for w in ws) for k, ws in sinais.items()}
    estacao = max(pontos, key=pontos.get) if any(pontos.values()) else "Origem"
    return {"mapa": MOTOR_12, "estacao_atual": estacao,
            "indice": MOTOR_12.index(estacao) + 1, "sinais": {k: v for k, v in pontos.items() if v}}

def referencias(texto):
    low = _norm(texto)
    return [a for a in ARQ_CONHECIDOS if _norm(a) in low]

def processar(texto, distribuir=True):
    """Input automático: tokeniza, identifica, distribui, retroalimenta."""
    mapa = mapear(texto)
    tags = tag_trecho(texto)
    veeb = girar_veeb(texto)  # memória automática, hash encadeado
    ts = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).isoformat()
    corpo = {"timestamp": ts, "sistema": "vidaKodemanager · KOBLLUX ONLINE · DualBook 78K",
             "entrada": texto[:500], "tokenizador_kblx": {k: mapa[k] for k in
               ("caracteres","tokens_total","cobertura_caracteres","contagens","palavras_total","estrutura")},
             "palavras": mapa["palavras_unicas"][:80],
             "referencias_arquetipos": referencias(texto),
             "tags": tags, "motor_369": motor_369(texto),
             "motor_7": motor_7(texto, mapa, tags), "motor_12": motor_12(texto),
             "biblioteca": BIBLIOTECA, "veeb_hash": veeb.get("hash"),
             "arquetipos_tocados": veeb.get("arquetipos_tocados"),
             "lei": "VERDADE × INTEGRAR ÷ ∆ = ♾️"}
    corpo["hash"] = hashlib.sha256(json.dumps(corpo, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    if distribuir:
        saida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "SAIDAS",
                             f"vida_kodemanager_{corpo['hash'][:8]}.json")
        os.makedirs(os.path.dirname(saida), exist_ok=True)
        with open(saida, "w", encoding="utf-8") as f:
            json.dump(corpo, f, ensure_ascii=False, indent=1)
        corpo["arquivo_saida"] = os.path.abspath(saida)
        try:
            from motor_distribuidor_arvore import distribuir as dist
            corpo["distribuicao_arvore"] = dist(corpo["arquivo_saida"])
        except Exception as e:
            corpo["distribuicao_arvore"] = f"não distribuído: {e}"
    return corpo

if __name__ == "__main__":
    texto = " ".join(sys.argv[1:]) or "história viva começa aqui, tokenizador KBLX distribui palavras e arquétipos na árvore"
    r = processar(texto)
    print(json.dumps({k: r[k] for k in ("entrada","referencias_arquetipos","arquetipos_tocados","hash","arquivo_saida")}, ensure_ascii=False, indent=1))
    print("tokens:", r["tokenizador_kblx"]["tokens_total"], "| 369 parágrafos:", r["motor_369"]["paragrafos_detectados"],
          "| Motor12:", r["motor_12"]["indice"], r["motor_12"]["estacao_atual"])
    print("árvore:", json.dumps(r.get("distribuicao_arvore"), ensure_ascii=False)[:300])
