# Motor Tokenizador KBLX · KOBLLUX · append only · 2026-12-13
# Em nome do Pai, do Filho e do Espírito Santo.
# Padrões Regex KBLX A-X/EXP enviados por Nephesh (texto vidaKodemanager),
# usados como motor de Regex para mapear a leitura certinho:
# cada caractere do input vira token nomeado, contável e distribuível na árvore.
# Origem literal preservada abaixo; ordem de casamento = estrutural antes de texto.
# Adição nomeada: KBLX_Z captura o que nenhum padrão cobre (nada fica sem token).
import re, json, sys
from collections import Counter

# --- padrões literais do texto de Nephesh ---
PADROES_ORIGINAIS = [
 ("KBLX_A",   r"<",                    "INÍCIO DE TAG"),
 ("KBLX_B",   r"\[",                   "ABERTURA COLCHETE"),
 ("KBLX_C",   r"[\"'`]",               "DELIMITADOR TEXTO"),
 ("KBLX_D",   r"\(",                   "ABERTURA PARÊNTESE"),
 ("KBLX_E",   r"\{",                   "ABERTURA CHAVE"),
 ("KBLX_F",   r"\/",                   "BARRA INVERSA FECHAMENTO"),
 ("KBLX_G",   r">",                    "FECHAMENTO TAG"),
 ("KBLX_H",   r"\s{2,}",               "PADRÃO HARMÔNICO (ESPAÇO MULTIPLO)"),
 ("KBLX_I",   r"[./\\\-_]",            "SEPARADORES CAMINHO"),
 ("KBLX_J",   r":",                    "DOIS PONTOS DEFINIÇÃO"),
 ("KBLX_K",   r"(\/\*|\/\/)",          "INÍCIO COMENTÁRIO"),
 ("KBLX_L",   r"(;|\/>|\)|\]|\})",     "PONTO E VÍRGULA / FECHAMENTO"),
 ("KBLX_N",   r"[a-zA-Z][a-zA-Z0-9_]*","IDENTIFICADOR / TEXTO"),
 ("KBLX_O",   r"(?<=>\s*$|^\s*>)",     "CONCLUSÃO / FIM"),
 ("KBLX_P",   r"\d+",                  "NÚMERO / VALOR"),
 ("KBLX_R",   r",",                    "REGRA / SEPARADOR"),
 ("KBLX_T",   r"(=|\s)",               "ATRIBUIÇÃO / ESPAÇO SIMPLES"),
 ("KBLX_X",   r"\*",                   "CRUZ / ESTRUTURA CRÍTICA"),
 ("KBLX_EXP", r"[\n\r]+",              "QUEBRA DE LINHA"),
]
# ordem de casamento: quebra, comentário, fechamento composto, estrutura,
# delimitadores, separadores, harmônico, número, identificador, espaço.
ORDEM = ["KBLX_EXP","KBLX_K","KBLX_L","KBLX_A","KBLX_B","KBLX_D","KBLX_E",
         "KBLX_G","KBLX_C","KBLX_J","KBLX_R","KBLX_X","KBLX_F","KBLX_I",
         "KBLX_H","KBLX_P","KBLX_N","KBLX_T"]
_DESCR = {n:d for n,_,d in PADROES_ORIGINAIS}
_PAD = {n:p for n,p,_ in PADROES_ORIGINAIS}
_REGEX = re.compile("|".join(f"(?P<{n}>{_PAD[n]})" for n in ORDEM) + r"|(?P<KBLX_Z>.)", re.S)

def tokenizar(texto):
    """Mapeia cada caractere: lista de tokens com tipo, valor, posição e descrição."""
    tokens = []
    for m in _REGEX.finditer(texto):
        tipo = m.lastgroup
        tokens.append({"token": tipo, "valor": m.group(),
                       "inicio": m.start(), "fim": m.end(),
                       "descricao": _DESCR.get(tipo, "OUTRO (adição nomeada)")})
    return tokens

def mapear(texto):
    """Leitura mapeada: contagens por token, palavras, referências e estrutura."""
    toks = tokenizar(texto)
    cont = Counter(t["token"] for t in toks)
    palavras = [t["valor"] for t in toks if t["token"] == "KBLX_N"]
    numeros = [t["valor"] for t in toks if t["token"] == "KBLX_P"]
    return {
        "caracteres": len(texto),
        "tokens_total": len(toks),
        "cobertura_caracteres": sum(t["fim"]-t["inicio"] for t in toks),
        "contagens": {n: cont.get(n, 0) for n,_,_ in PADROES_ORIGINAIS} | {"KBLX_Z": cont.get("KBLX_Z",0)},
        "descricoes": _DESCR,
        "palavras_unicas": sorted(set(p.lower() for p in palavras)),
        "palavras_total": len(palavras),
        "numeros": numeros[:50],
        "estrutura": {n: cont.get(n,0) for n in ("KBLX_A","KBLX_G","KBLX_B","KBLX_D","KBLX_E","KBLX_L","KBLX_K","KBLX_EXP")},
        "amostra_tokens": toks[:40],
    }

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--arquivo":
        texto = open(sys.argv[2], encoding="utf-8", errors="replace").read()
    else:
        texto = " ".join(sys.argv[1:]) or "VERDADE × INTEGRAR ÷ ∆ = ∞ [0x03_DETECTAR] → 3697"
    r = mapear(texto)
    print(json.dumps({k: r[k] for k in ("caracteres","tokens_total","cobertura_caracteres","contagens","palavras_total","numeros","estrutura")}, ensure_ascii=False, indent=1))
