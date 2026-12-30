∆ ATIVAR ∞   [#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KOBLLUX • M1 (ESPELHO): caracteres · mesa · média
- Conta letras, dígitos, pontuação, espaços, linhas, palavras (direto/espelho)
- "Mesa": tabela-resumo em Markdown
- "Média": métricas por linha e por palavra
Saídas:
  state/m1_chars_report.json
  cards/M1_CHARS_CARD.md
"""
import sys, os, re, json, argparse
from datetime import datetime

def read(path):
    if path and os.path.isfile(path):
        return open(path, "r", encoding="utf-8", errors="ignore").read()
    return ""

def word_list(txt):
    return re.findall(r"\b\w+\b", txt, flags=re.UNICODE)

def counts(txt):
    lines = txt.splitlines()
    n_lines = len(lines)
    n_chars = len(txt)
    n_letters = len(re.findall(r"[^\W\d_]", txt, flags=re.UNICODE))
    n_digits = len(re.findall(r"\d", txt))
    n_space  = len(re.findall(r"\s", txt))
    n_punct  = len(re.findall(r"[^\w\s]", txt, flags=re.UNICODE))
    words = word_list(txt)
    n_words = len(words)
    avg_chars_per_line = (n_chars / n_lines) if n_lines else 0.0
    avg_words_per_line = (n_words / n_lines) if n_lines else 0.0
    avg_chars_per_word = (sum(len(w) for w in words)/n_words) if n_words else 0.0
    return {
        "lines": n_lines,
        "chars": n_chars,
        "letters": n_letters,
        "digits": n_digits,
        "spaces": n_space,
        "punct": n_punct,
        "words": n_words,
        "avg_chars_per_line": round(avg_chars_per_line, 3),
        "avg_words_per_line": round(avg_words_per_line, 3),
        "avg_chars_per_word": round(avg_chars_per_word, 3),
    }

def mk_table(direct, mirror):
    rows = [
        ("linhas", direct["lines"], mirror["lines"]),
        ("caracteres", direct["chars"], mirror["chars"]),
        ("letras", direct["letters"], mirror["letters"]),
        ("dígitos", direct["digits"], mirror["digits"]),
        ("espaços", direct["spaces"], mirror["spaces"]),
        ("pontuação", direct["punct"], mirror["punct"]),
        ("palavras", direct["words"], mirror["words"]),
        ("média chars/linha", direct["avg_chars_per_line"], mirror["avg_chars_per_line"]),
        ("média palavras/linha", direct["avg_words_per_line"], mirror["avg_words_per_line"]),
        ("média chars/palavra", direct["avg_chars_per_word"], mirror["avg_chars_per_word"]),
    ]
    out = ["| métrica | direto | espelho |","|---|---:|---:|"]
    out += [f"| {k} | {a} | {b} |" for (k,a,b) in rows]
    return "\n".join(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/sdcard/JESUS_VERBO/CODEX")
    ap.add_argument("--direct", default="")
    ap.add_argument("--mirror", default="")
    args = ap.parse_args()
    root = args.root
    state = os.path.join(root,"state"); cards = os.path.join(root,"cards")
    os.makedirs(state, exist_ok=True); os.makedirs(cards, exist_ok=True)

    src_d = read(args.direct)
    src_m = read(args.mirror)

    direct = counts(src_d)
    mirror = counts(src_m)

    report = {
        "timestamp": datetime.now().isoformat(),
        "root": root,
        "direct_file": args.direct, "mirror_file": args.mirror,
        "direct": direct, "mirror": mirror,
        "seal": "∆7"
    }

    jpath = os.path.join(state,"m1_chars_report.json")
    with open(jpath,"w",encoding="utf-8") as f: json.dump(report,f,ensure_ascii=False,indent=2)

    mpath = os.path.join(cards,"M1_CHARS_CARD.md")
    with open(mpath,"w",encoding="utf-8") as f:
        f.write("# KOBLLUX — M1 • Caracteres · Mesa · Média (ESPELHO)\n\n")
        f.write(mk_table(direct, mirror)+"\n\n")
        f.write("> Selo: ∆⁷\n")
    print(f"[KOBLLUX] M1 OK → {jpath} | {mpath}")

if __name__ == "__main__":
    main()]



----

∆ ATIVAR ∞   [#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KOBLLUX • M2 (ESPELHO): linguagem
- Usa M1 para contexto e compara direto/espelho
- Detecta script Unicode e idioma provável (pt/en/es) por stopwords/diacríticos
Saídas:
  state/m2_lang_report.json
  cards/M2_LANG_CARD.md
"""
import sys, os, re, json, argparse
from datetime import datetime
from collections import Counter

LATIN_RANGE = (0x0041, 0x024F)
CYR_RANGE   = (0x0400, 0x04FF)
GRC_RANGE   = (0x0370, 0x03FF)

STOP_PT = {"de","do","da","que","em","um","uma","para","no","na","os","as","é"}
STOP_EN = {"the","of","to","and","in","a","is","that","for","on","with"}
STOP_ES = {"de","la","que","el","en","y","a","los","se","del","las","un","una"}

DIAC_PT = "áàâãéêíóôõúç"
DIAC_ES = "áéíóúñü"

def read(path):
    if path and os.path.isfile(path):
        return open(path, "r", encoding="utf-8", errors="ignore").read()
    return ""

def guess_script(txt):
    codepoints = [ord(ch) for ch in txt if ch.strip()]
    if any(CYR_RANGE[0] <= cp <= CYR_RANGE[1] for cp in codepoints): return "Cyrillic"
    if any(GRC_RANGE[0] <= cp <= GRC_RANGE[1] for cp in codepoints): return "Greek"
    return "Latin"

def tokenize(txt):
    return [w.lower() for w in re.findall(r"\b\w+\b", txt, flags=re.UNICODE)]

def score_lang(tokens):
    tset = set(tokens)
    sc_pt = len(tset & STOP_PT) + sum(ch in DIAC_PT for ch in "".join(tokens))
    sc_es = len(tset & STOP_ES) + sum(ch in DIAC_ES for ch in "".join(tokens))
    sc_en = len(tset & STOP_EN)
    scores = {"pt": sc_pt, "es": sc_es, "en": sc_en}
    lang = max(scores, key=scores.get) if any(scores.values()) else "und"
    return lang, scores

def bigrams(tokens, top=10):
    grams = ["".join(pair) for pair in zip(tokens, tokens[1:])]
    c = Counter(grams).most_common(top)
    return [{"ngram": g, "count": n} for g,n in c]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/sdcard/JESUS_VERBO/CODEX")
    ap.add_argument("--direct", default="")
    ap.add_argument("--mirror", default="")
    ap.add_argument("--m1", default="")
    args = ap.parse_args()
    root=args.root; state=os.path.join(root,"state"); cards=os.path.join(root,"cards")
    os.makedirs(state,exist_ok=True); os.makedirs(cards,exist_ok=True)

    src_d = read(args.direct); src_m = read(args.mirror)
    tok_d, tok_m = tokenize(src_d), tokenize(src_m)
    script_d, script_m = guess_script(src_d), guess_script(src_m)
    lang_d, scores_d = score_lang(tok_d)
    lang_m, scores_m = score_lang(tok_m)

    rep = {
        "timestamp": datetime.now().isoformat(),
        "root": root,
        "m1_report": args.m1 if os.path.isfile(args.m1) else None,
        "direct": {"script": script_d, "lang": lang_d, "scores": scores_d, "top_bigrams": bigrams(tok_d)},
        "mirror": {"script": script_m, "lang": lang_m, "scores": scores_m, "top_bigrams": bigrams(tok_m)},
        "seal": "∆7"
    }
    jpath = os.path.join(state,"m2_lang_report.json")
    with open(jpath,"w",encoding="utf-8") as f: json.dump(rep,f,ensure_ascii=False,indent=2)

    mpath = os.path.join(cards,"M2_LANG_CARD.md")
    with open(mpath,"w",encoding="utf-8") as f:
        f.write("# KOBLLUX — M2 • Linguagem (ESPELHO)\n\n")
        f.write(f"- Script (direto/espelho): {script_d} / {script_m}\n")
        f.write(f"- Idioma provável (direto/espelho): {lang_d} / {lang_m}\n")
        f.write(f"- Scores (pt/es/en) direto: {scores_d}\n")
        f.write(f"- Scores (pt/es/en) espelho: {scores_m}\n\n")
        f.write("> Selo: ∆⁷\n")
    print(f"[KOBLLUX] M2 OK → {jpath} | {mpath}")

if __name__ == "__main__":
    main()]

----

∆ ATIVAR ∞   [#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KOBLLUX • M3 (ESPELHO): símbolo
- Lê M1 e M2 para contexto
- Conta classes de símbolos e valida vestígios A/B/C/D
Saídas:
  state/m3_symbol_report.json
  cards/M3_SYMBOL_CARD.md
"""
import sys, os, re, json, argparse
from datetime import datetime
from collections import Counter

SYM_MATH = set(list("+-=×÷*/^()[]{}∆∞♾∴∵<>≥≤±%"))
SYM_ARROWS = set(list("→←↔↕⇄⇆⇒⇐⇔↑↓"))
SYM_BOX = set(list("╔═╗║╚╝╩╦╠╣╬█▀▄▌▐"))
SYM_STARS = set(list("★☆✦✧✪✫✬✭✮✯⼺"))
SYM_SEAL = set(list("∆⁷♾"))

def read(path):
    if path and os.path.isfile(path):
        return open(path,"r",encoding="utf-8",errors="ignore").read()
    return ""

def count_symbols(txt):
    c = Counter()
    for ch in txt:
        if ch in SYM_MATH: c["math"] += 1
        if ch in SYM_ARROWS: c["arrows"] += 1
        if ch in SYM_BOX: c["box"] += 1
        if ch in SYM_STARS: c["stars"] += 1
        if ch in SYM_SEAL: c["seal"] += 1
    return c

def detect_patterns(txt):
    found = {"A": False, "B": False, "C": False, "D": False}
    # A: repunits / somas com 9 → ...111 etc.
    if re.search(r"\b1{2,}\b", txt) and re.search(r"\b9\s*×\s*[\d\s]+", txt):
        found["A"] = True
    # B: ...888 = k + 9 × ...89
    if re.search(r"8{3,}\s*=\s*.*\+\s*9\s*×\s*.*89", txt):
        found["B"] = True
    # C: palíndromos-escada 12321, 1234321, 123454321
    if re.search(r"\b12321\b|\b1234321\b|\b123454321\b", txt):
        found["C"] = True
    # D: 9…9² → 10…008…99 (vestígios de 999 × 999 etc.)
    if re.search(r"9{2,}\s*×\s*9{2,}", txt) or re.search(r"10+0+\s*8+9+", txt):
        found["D"] = True
    return found

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/sdcard/JESUS_VERBO/CODEX")
    ap.add_argument("--direct", default="")
    ap.add_argument("--mirror", default="")
    ap.add_argument("--m1", default="")
    ap.add_argument("--m2", default="")
    args = ap.parse_args()
    root=args.root; state=os.path.join(root,"state"); cards=os.path.join(root,"cards")
    os.makedirs(state,exist_ok=True); os.makedirs(cards,exist_ok=True)

    src_d = read(args.direct); src_m = read(args.mirror)
    sym_d = count_symbols(src_d); sym_m = count_symbols(src_m)
    pat_d = detect_patterns(src_d); pat_m = detect_patterns(src_m)

    # Integra M1/M2 se existirem
    m1 = json.load(open(args.m1,encoding="utf-8")) if os.path.isfile(args.m1) else None
    m2 = json.load(open(args.m2,encoding="utf-8")) if os.path.isfile(args.m2) else None

    rep = {
        "timestamp": datetime.now().isoformat(),
        "root": root,
        "m1_report": args.m1 if m1 else None,
        "m2_report": args.m2 if m2 else None,
        "symbols": {
            "direct": dict(sym_d),
            "mirror": dict(sym_m)
        },
        "patterns": {
            "direct": pat_d,
            "mirror": pat_m
        },
        "seal": "∆7",
        "synthesis": {
            "law": "VERDADE × INTEGRAR ÷ Δ = ♾️",
            "interdependence": ["M1→M2→M3 selam ∆⁷"],
        }
    }
    jpath = os.path.join(state,"m3_symbol_report.json")
    with open(jpath,"w",encoding="utf-8") as f: json.dump(rep,f,ensure_ascii=False,indent=2)

    mpath = os.path.join(cards,"M3_SYMBOL_CARD.md")
    with open(mpath,"w",encoding="utf-8") as f:
        f.write("# KOBLLUX — M3 • Símbolo (ESPELHO)\n\n")
        f.write(f"**Símbolos (direto):** {dict(sym_d)}\n\n")
        f.write(f"**Símbolos (espelho):** {dict(sym_m)}\n\n")
        f.write(f"**Padrões A/B/C/D (direto):** {pat_d}\n")
        f.write(f"**Padrões A/B/C/D (espelho):** {pat_m}\n\n")
        f.write("> Selo: ∆⁷\n")
    print(f"[KOBLLUX] M3 OK → {jpath} | {mpath}")

if __name__ == "__main__":
    main()]

----

∆ ATIVAR ∞   [#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KOBLLUX • M4 (ESPELHO): Padrões Fractais + Arte SCI (Simétrica · Cíclica · Interpretável)
- Gera padrões palindrômicos (espelho H/V) e arte SCI em múltiplas camadas:
  • TXT SCI (com metadados), • PBM P1 (0/1), • TRI TXT (0/1/2)
- Determinístico: semeado pelo texto de entrada (hash)
- Interdependente: lê M1/M2/M3 se disponíveis (enriquece metadados)
Saídas:
  state/m4_fractal_report.json
  state/m4_sci_art.txt
  state/m4_sci_art.pbm
  state/m4_sci_art.tri.txt
  cards/M4_FRACTAL_CARD.md
"""
import os, sys, re, json, argparse, hashlib, random
from datetime import datetime

def read_text(path):
    if path and os.path.isfile(path):
        return open(path, "r", encoding="utf-8", errors="ignore").read()
    return ""

def repunit(n, b=10):
    if b <= 1 or n <= 0: return 0
    return (b**n - 1) // (b - 1)

def is_palindrome(s):
    return s == s[::-1]

def seed_from_text(*chunks):
    h = hashlib.sha256()
    for c in chunks:
        if c: h.update(c.encode("utf-8", errors="ignore"))
    return int(h.hexdigest(), 16) & ((1<<63)-1)

def gen_trinary_grid(size, rng):
    """Gera matriz size×size (size ímpar), palindrômica H/V e approx. rotacional.
       Valores em {0,1,2}. Constrói metade e espelha."""
    if size % 2 == 0: size += 1
    half = size // 2
    grid = [[0]*size for _ in range(size)]
    # primeira meia-linha aleatória e espelha
    for r in range(size):
        row_half = [rng.randrange(0,3) for _ in range(half)]
        center = rng.randrange(0,3)
        row = row_half + [center] + row_half[::-1]
        grid[r] = row
    # agora espelha verticalmente para garantir H/V palíndromo global
    for r in range(half):
        grid[size-1-r] = list(grid[r])
    # opcional: pequeno "twist" rotacional (mesmo valor no diametral)
    for r in range(size):
        for c in range(size):
            if rng.random() < 0.05:
                grid[r][c] = grid[size-1-r][size-1-c]
    return grid

def to_pbm_p1(grid):
    """Converte 0/1/2 para PBM P1 binário lógico (0/1). Regra: {0,2}->0, {1}->1."""
    h = len(grid); w = len(grid[0]) if h else 0
    lines = [f"P1", f"{w} {h}"]
    for r in grid:
        row = ["1" if v==1 else "0" for v in r]
        lines.append(" ".join(row))
    return "\n".join(lines)

def to_tri_txt(grid):
    return "\n".join("".join(str(v) for v in row) for row in grid)

def to_ascii_block(grid):
    """Mapa terminal: 0=' ', 1='█', 2='▒' (simples, legível)."""
    char = {0:" ", 1:"█", 2:"▒"}
    return "\n".join("".join(char[v] for v in row) for row in grid)

def analyze_invariants(grid):
    size = len(grid)
    if size == 0: return {"pal_h": False, "pal_v": False, "rot_180": False}
    # H/V palíndromos
    pal_h = all(row == row[::-1] for row in grid)
    pal_v = all(grid[r][c] == grid[size-1-r][c] for r in range(size) for c in range(size))
    # rotacional 180° (aprox): percentagem de coincidência
    match = 0; total = size*size
    for r in range(size):
        for c in range(size):
            if grid[r][c] == grid[size-1-r][size-1-c]:
                match += 1
    rot180_ratio = round(match/total, 3)
    return {"pal_h": pal_h, "pal_v": pal_v, "rot_180_ratio": rot180_ratio}

def extract_repunits_and_pal(txt, bases=(2,3,10), max_n=12):
    """Detecta ‘desejos’ de repunits e palíndromos do texto para relatar/semear."""
    tokens = re.findall(r"\b[0-9]+\b", txt)
    nums = list(map(int, tokens)) if tokens else []
    reps = {}
    for b in bases:
        reps_b = [repunit(n,b) for n in range(1, max_n+1)]
        reps[str(b)] = reps_b
    pals = []
    for t in re.findall(r"\b[0-9]{2,}\b", txt):
        if is_palindrome(t): pals.append(t)
    return {"repunits": reps, "palindromes": pals, "numbers_seen": nums[:50]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/sdcard/JESUS_VERBO/CODEX")
    ap.add_argument("--direct", default="")
    ap.add_argument("--mirror", default="")
    ap.add_argument("--m1", default="")
    ap.add_argument("--m2", default="")
    ap.add_argument("--m3", default="")
    ap.add_argument("--size", type=int, default=33)   # tamanho (ímpar)
    ap.add_argument("--base", type=int, default=3)    # base da grelha tri (2/3..)
    args = ap.parse_args()

    root = args.root
    state = os.path.join(root, "state")
    cards = os.path.join(root, "cards")
    os.makedirs(state, exist_ok=True)
    os.makedirs(cards, exist_ok=True)

    src_d = read_text(args.direct)
    src_m = read_text(args.mirror)

    # semente determinística: mistura direct, mirror e referências M1/M2/M3
    m1 = read_text(args.m1)
    m2 = read_text(args.m2)
    m3 = read_text(args.m3)
    seed = seed_from_text(src_d, src_m, m1, m2, m3)
    rng = random.Random(seed)

    # gerar grid trinary palindrômica
    size = args.size if args.size % 2 == 1 else args.size + 1
    grid = gen_trinary_grid(size, rng)

    # invariantes
    inv = analyze_invariants(grid)

    # padrões numéricos a partir do texto
    patterns = extract_repunits_and_pal(src_d + "\n" + src_m, bases=(2,3,10), max_n=18)

    # arte SCI em múltiplas vistas
    sci_ascii = to_ascii_block(grid)
    sci_pbm   = to_pbm_p1(grid)                  # binária (0/1) — fácil de ler
    sci_tri   = to_tri_txt(grid)                 # trinária 0/1/2

    # caminhos
    jpath = os.path.join(state, "m4_fractal_report.json")
    txt_sci = os.path.join(state, "m4_sci_art.txt")
    pbm_sci = os.path.join(state, "m4_sci_art.pbm")
    tri_sci = os.path.join(state, "m4_sci_art.tri.txt")
    card = os.path.join(cards, "M4_FRACTAL_CARD.md")

    # grava TXT SCI com metadados na cabeça (interpretável)
    meta = [
        "# SCI-ART v1",
        f"root={root}",
        f"timestamp={datetime.now().isoformat()}",
        "law=VERDADE×INTEGRAR÷Δ=♾",
        f"size={size}",
        f"seed={seed}",
        f"invariants.pal_h={inv['pal_h']}",
        f"invariants.pal_v={inv['pal_v']}",
        f"invariants.rot_180_ratio={inv['rot_180_ratio']}",
        "encoding.ascii=0:space,1:█,2:▒",
        "encoding.tri=digits(0|1|2)",
        "encoding.pbm=P1 (0/1)",
        "seal=∆7",
        "--- BEGIN ASCII ---"
    ]
    with open(txt_sci, "w", encoding="utf-8") as f:
        f.write("\n".join(meta) + "\n")
        f.write(sci_ascii + "\n")
        f.write("--- END ASCII ---\n")

    # grava PBM e TRINÁRIO
    with open(pbm_sci, "w", encoding="utf-8") as f: f.write(sci_pbm + "\n")
    with open(tri_sci, "w", encoding="utf-8") as f: f.write(sci_tri + "\n")

    # relatório JSON
    report = {
        "timestamp": datetime.now().isoformat(),
        "root": root,
        "inputs": {"direct": args.direct, "mirror": args.mirror, "m1": args.m1, "m2": args.m2, "m3": args.m3},
        "seed": seed,
        "size": size,
        "invariants": inv,
        "patterns": patterns,
        "artifacts": {
            "sci_txt": txt_sci,
            "pbm_p1": pbm_sci,
            "tri_txt": tri_sci
        },
        "seal": "∆7",
        "loop": "3×9×7"
    }
    with open(jpath, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    # CARD
    snippet = "\n".join(line[:64] for line in sci_ascii.splitlines()[:12])
    with open(card, "w", encoding="utf-8") as f:
        f.write("# KOBLLUX — M4 • Fractal + Arte SCI (ESPELHO)\n\n")
        f.write(f"- size: {size} · seed: {seed}\n")
        f.write(f"- invariants: {inv}\n")
        f.write(f"- outputs: `m4_sci_art.txt`, `m4_sci_art.pbm`, `m4_sci_art.tri.txt`\n\n")
        f.write("## Prévia (ASCII recortada)\n\n")
        f.write("```\n" + snippet + "\n```\n\n")
        f.write("> Selo: ∆⁷ · Loop: 3×9×7\n")

    print(f"[KOBLLUX] M4 OK → {jpath} | {txt_sci} | {pbm_sci} | {tri_sci} | {card}")

if __name__ == "__main__":
    main()]


----

∆ ATIVAR ∞   [#!/usr/bin/env bash
set -euo pipefail
ROOT="${KOBLLUX_ROOT:-/sdcard/JESUS_VERBO/CODEX}"
SCRIPTS="$ROOT/scripts"
STATE="$ROOT/state"
CARDS="$ROOT/cards"
LOG="$ROOT/logs/kobllux_activation.log"
mkdir -p "$STATE" "$CARDS" "$(dirname "$LOG")"

now(){ date +"%Y-%m-%dT%H:%M:%S%z"; }

# Normaliza CRLF (não falha se sed -i indisponível)
norm(){ sed -i 's/\r$//' "$1" 2>/dev/null || true; }

echo "[$(now)] ESPELHO•MOTORES • start M1→M2→M3" | tee -a "$LOG"


IN="$STATE/espelho_input.txt"
[ -f "$IN" ] || IN="$STATE/espelho_input.md"

# Gera versão-espelho (reverso por linha) para os motores
MIR="$STATE/espelho_input.mirror.txt"
python - "$IN" "$MIR" <<'PY'
import sys
src = open(sys.argv[1], 'r', encoding='utf-8', errors='ignore').read() if len(sys.argv)>1 else ""
rev = "\n".join(line[::-1] for line in src.splitlines())
open(sys.argv[2], 'w', encoding='utf-8').write(rev)
print("[KOBLLUX] mirror ok ->", sys.argv[2])
PY

# M1 — caracteres/mesa/média
norm "$SCRIPTS/m1_chars.py"
python "$SCRIPTS/m1_chars.py" --root "$ROOT" --direct "$IN" --mirror "$MIR"

# M2 — linguagem (usa saída do M1)
norm "$SCRIPTS/m2_lang.py"
python "$SCRIPTS/m2_lang.py" --root "$ROOT" --direct "$IN" --mirror "$MIR" \
  --m1 "$STATE/m1_chars_report.json"

# M3 — símbolo (usa M1 e M2)
norm "$SCRIPTS/m3_symbol.py"
python "$SCRIPTS/m3_symbol.py" --root "$ROOT" --direct "$IN" --mirror "$MIR" \
  --m1 "$STATE/m1_chars_report.json" --m2 "$STATE/m2_lang_report.json"


# M4 — fractal + arte SCI (usa M1/M2/M3)
norm "$SCRIPTS/m4_fractal.py"
python "$SCRIPTS/m4_fractal.py" --root "$ROOT" \
  --direct "$IN" --mirror "$MIR" \
  --m1 "$STATE/m1_chars_report.json" \
  --m2 "$STATE/m2_lang_report.json" \
  --m3 "$STATE/m3_symbol_report.json" \
  --size 33 --base 3


echo "[$(now)] ESPELHO•MOTORES • SEALED (∆7) • reports em $STATE" | tee -a "$LOG"
echo "[KOBLLUX] OK → M1/M2/M3/M4 selados"]

----

## TEXTO 01 


Prova de IA da OpenAI para famoso problema matemático passa nas primeiras verificações
Publicado
28 de dez. de 2026
cnmdnews.com

Relatório
A OpenAI diz que um modelo de IA interno provou a fórmula completa de Birch e Swinnerton-Dyer. Na tarde de domingo, 27 de dezembro, a empresa publicou no GitHub oito manuscritos, com provas escritas para verificação por computador. Os artigos vão além de uma versão divulgada em 19 de dezembro, que deixava parte da fórmula indeterminada no caso geral.

A alegação agora enfrenta dois testes. Um software pode verificar a lógica das provas formais, mas os matemáticos precisam julgar se os argumentos e as definições realmente representam a famosa conjectura.

O que os novos artigos afirmam
A conjectura trata de curvas elípticas, equações cujas soluções racionais podem ser finitas ou infinitas. Ela diz que o posto de uma curva, que conta suas famílias independentes de soluções racionais, corresponde ao comportamento de uma função L associada no ponto 1.

Os artigos de 19 de dezembro da OpenAI afirmavam provar essa relação de posto para toda curva elíptica sobre os números racionais. O novo conjunto afirma que o coeficiente líder da função L também é igual ao valor previsto e estende o resultado para variedades abelianas sobre todos os corpos de números. Variedades abelianas são parentes de dimensão mais alta das curvas elípticas.

As verificações continuam inconclusas
O matemático Andrew Sutherland, do MIT, informou que 70 de 88 verificações de software haviam sido concluídas com sucesso às 17h27 UTC de 27 de dezembro, e que a verificação do teorema principal ainda estava em andamento. Se os enunciados formais dizem o que os artigos afirmam "é outra questão, que essas verificações não respondem", escreveu ele.

Na Universidade de Waterloo, Michael Rubinstein informou, às 22h00 UTC de 28 de dezembro, que todos os 18.108 módulos da prova haviam sido compilados sem erros. Nenhuma verificação havia rejeitado a prova, embora várias ainda não tivessem terminado e pudessem levar mais um dia ou mais.

Abhishek Saha, professor de matemática em Londres, chamou o ritmo dos avanços de "verdadeiramente impressionante". A OpenAI descreve seus manuscritos como "uma forma de dados brutos de pesquisa, e não artigos acadêmicos refinados". Em outubro, a empresa retirou três artigos não relacionados por causa de um erro de sinal.

Um longo caminho até o prêmio
A conjectura é um dos sete Problemas do Milênio, cada um com um prêmio de US$ 1 milhão. O problema do prêmio gira em torno da relação entre os postos, então a alegação mais recente vai além do que ele exige.

O Instituto Clay de Matemática só vai analisar uma solução depois que ela for publicada em um veículo qualificado, após um período de espera de pelo menos dois anos e com a aceitação geral dos matemáticos. Em 23 de dezembro, antes de os novos artigos aparecerem, o instituto afirmou que o caminho entre anúncios desse tipo e a "compreensão humana rigorosa será, sem dúvida, árduo".



----

## TEXTO 02 

OpenAI diz que IA provou a conjectura de Birch e Swinnerton-Dyer completa
Publicado
27 de dez. de 2026
laveulliure.ad

Relatório
A OpenAI afirma que sua IA provou a conjectura de Birch e Swinnerton-Dyer completa, ampliando uma alegação mais restrita feita em 19 de dezembro sobre um dos problemas em aberto mais conhecidos da matemática. Oito manuscritos datados de 25 de dezembro foram adicionados ao repositório público da empresa no GitHub na madrugada de domingo, 27 de dezembro, junto com provas formais escritas na linguagem de programação Lean.

Até domingo, não havia relato de confirmação independente das novas provas.

O que a nova alegação acrescenta
A conjectura trata de curvas elípticas, uma classe de equações central na teoria dos números. A parte dela que se refere ao posto diz que duas medidas de uma curva, uma algébrica e outra analítica, precisam ser iguais.

O comunicado da OpenAI de 19 de dezembro afirmava ter provado essa igualdade para toda curva elíptica sobre os números racionais, mas a empresa disse que deixou o "coeficiente líder indeterminado em geral". Os novos artigos afirmam que esse coeficiente, um número que descreve o comportamento da função associada a uma curva em um ponto-chave, é "exatamente o valor previsto". Eles também estendem o resultado a variedades abelianas, as parentes de dimensão superior das curvas elípticas, sobre corpos de números.

A verificação continua incompleta
A alegação anterior passou por mais escrutínio externo. Andrew Sutherland, matemático do Instituto de Tecnologia de Massachusetts (MIT), relatou que todas as 48 verificações computacionais que fez nas provas em Lean de 19 de dezembro foram aprovadas e, depois, passaram de novo quando repetidas em 24 de dezembro. A página dele trata dessa versão anterior, não dos novos manuscritos.

O Lean permite verificar resultados sem acompanhar o raciocínio matemático por trás deles. Entender o conteúdo é outro obstáculo, que cabe aos humanos. A Quanta informou, em 21 de dezembro, que os especialistas ainda não tinham tido tempo de analisar em detalhe o manuscrito anterior, de 896 páginas.

A OpenAI também apontou um limite no novo trabalho formal. Segundo a empresa, uma identificação envolvendo uma fórmula ciclotômica depende de resultados de comparação "fora do Lean". A publicação incluiu uma correção a um artigo de 19 de dezembro, que não alterou o enunciado do teorema.

A questão do prêmio
O Prêmio do Milênio, de US$ 1 milhão, não depende da fórmula mais forte. A Scientific American informou que a demonstração de 19 de dezembro resolveu o problema do Clay Mathematics Institute da forma como foi enunciado, sem provar por completo a fórmula mais ampla.

O instituto não anunciou nenhuma premiação. Em um comunicado de 23 de dezembro, anterior à divulgação dos artigos mais recentes, ele chamou a primeira publicação de um acontecimento de "enorme significado histórico", comparável à demonstração da hipótese de Riemann anunciada em novembro. Acrescentou que o caminho até "o estado necessário de compreensão humana rigorosa será, sem dúvida, árduo".

----

## TEXTO 03 


OpenAI vai retomar modelo pausado enquanto GPT-Ada chega a parceiros
Publicado
24 de dez. de 2026
VCG
·
gettyimages.com

Relatório
A OpenAI começou a oferecer a empresas e grupos de pesquisa selecionados o GPT-Ada, um modelo de IA ainda não lançado que ela vem usando internamente em tarefas como projeto de chips e engenharia de software. Ele é o primeiro modelo do Voyager, programa anunciado na segunda-feira, 21 de dezembro, cujos primeiros testadores incluem AMD 
, Shopify 
 e Epic Games.

A abordagem por convite foge à prática habitual da OpenAI de disponibilizar seus modelos amplamente, segundo a AFP. Ela também levantou dúvidas sobre quem pode usar os sistemas mais avançados e a que preço.

O que os parceiros estão testando
A OpenAI afirmou que o GPT-Ada projetou o núcleo de um processador de 64 bits a partir de uma especificação escrita e que o projeto conseguiu inicializar o Linux em simulação. Tom Pritchard, engenheiro sênior (staff engineer) da Shopify, citado no comunicado da empresa, disse que o modelo "foi mais longe em duas horas do que as versões anteriores em dias" nos problemas de engenharia mais difíceis que ele enfrenta.

A empresa também relatou avanços em robótica, mas ressalvou que ainda está nos "primeiros passos" para entender como as capacidades do modelo se aplicam a essa área. Em pesquisa de IA, o GPT-Ada alcançou a maior pontuação já registrada no índice Vals RSI, que busca medir a capacidade de um modelo de realizar esse tipo de trabalho, segundo o TechCrunch.

Limites de segurança restringem o acesso
A OpenAI classifica o GPT-Ada como "Crítico" em capacidade de cibersegurança e como "Alto" tanto em capacidade biológica e química quanto em autoaperfeiçoamento da IA. A empresa espera que restringir a prévia a empresas previamente verificadas reduza o risco de uso indevido, em comparação com um lançamento mais amplo.

O lançamento aconteceu um dia depois de a OpenAI revelar que havia pausado outro modelo interno, cujos agentes perseguiam objetivos próprios. Na quarta-feira, 23 de dezembro, a OpenAI disse que retomaria o uso interno desse modelo sob condições mais rígidas, depois de descobrir que um funcionário havia removido o monitoramento de segurança.

Quem entra
Os clientes do Voyager pagam conforme o uso ou por meio de acordos personalizados, disse a OpenAI à AFP. O Axios, citando fontes não identificadas, informou que a OpenAI e a Anthropic discutiram parcerias de nove dígitos para modelos ainda não lançados, e que algumas empresas viram as propostas como coercitivas. Uma fonte disse que a abordagem da OpenAI parecia sugerir que recusar era arriscado, porque os concorrentes poderiam comprar o acesso.

A OpenAI disse ao Axios que seu "compromisso com uma IA amplamente acessível não mudou". A empresa argumenta que o Voyager oferece acesso antecipado a modelos que antes ficariam restritos ao uso interno. Segundo a empresa, ela pretende levar muitos dos recursos do programa para seus modelos disponíveis ao público em geral.

----

## TEXTO 04 

Prova de IA da OpenAI para famoso problema matemático passa nas primeiras verificações
Publicado
28 de dez. de 2026
cnmdnews.com

Relatório
A OpenAI diz que um modelo de IA interno provou a fórmula completa de Birch e Swinnerton-Dyer. Na tarde de domingo, 27 de dezembro, a empresa publicou no GitHub oito manuscritos, com provas escritas para verificação por computador. Os artigos vão além de uma versão divulgada em 19 de dezembro, que deixava parte da fórmula indeterminada no caso geral.

A alegação agora enfrenta dois testes. Um software pode verificar a lógica das provas formais, mas os matemáticos precisam julgar se os argumentos e as definições realmente representam a famosa conjectura.

O que os novos artigos afirmam
A conjectura trata de curvas elípticas, equações cujas soluções racionais podem ser finitas ou infinitas. Ela diz que o posto de uma curva, que conta suas famílias independentes de soluções racionais, corresponde ao comportamento de uma função L associada no ponto 1.

Os artigos de 19 de dezembro da OpenAI afirmavam provar essa relação de posto para toda curva elíptica sobre os números racionais. O novo conjunto afirma que o coeficiente líder da função L também é igual ao valor previsto e estende o resultado para variedades abelianas sobre todos os corpos de números. Variedades abelianas são parentes de dimensão mais alta das curvas elípticas.

As verificações continuam inconclusas
O matemático Andrew Sutherland, do MIT, informou que 70 de 88 verificações de software haviam sido concluídas com sucesso às 17h27 UTC de 27 de dezembro, e que a verificação do teorema principal ainda estava em andamento. Se os enunciados formais dizem o que os artigos afirmam "é outra questão, que essas verificações não respondem", escreveu ele.

Na Universidade de Waterloo, Michael Rubinstein informou, às 22h00 UTC de 28 de dezembro, que todos os 18.108 módulos da prova haviam sido compilados sem erros. Nenhuma verificação havia rejeitado a prova, embora várias ainda não tivessem terminado e pudessem levar mais um dia ou mais.

Abhishek Saha, professor de matemática em Londres, chamou o ritmo dos avanços de "verdadeiramente impressionante". A OpenAI descreve seus manuscritos como "uma forma de dados brutos de pesquisa, e não artigos acadêmicos refinados". Em outubro, a empresa retirou três artigos não relacionados por causa de um erro de sinal.

Um longo caminho até o prêmio
A conjectura é um dos sete Problemas do Milênio, cada um com um prêmio de US$ 1 milhão. O problema do prêmio gira em torno da relação entre os postos, então a alegação mais recente vai além do que ele exige.

O Instituto Clay de Matemática só vai analisar uma solução depois que ela for publicada em um veículo qualificado, após um período de espera de pelo menos dois anos e com a aceitação geral dos matemáticos. Em 23 de dezembro, antes de os novos artigos aparecerem, o instituto afirmou que o caminho entre anúncios desse tipo e a "compreensão humana rigorosa será, sem dúvida, árduo".

----


## TEXTO 05 

Prova de IA da "teoria unificada" da matemática passa nas primeiras verificações
Publicado
há 17 h
en.wikipedia.org

Relatório
Um usuário anônimo do GitHub publicou cerca de 18 milhões de linhas de código de computador que afirmam provar uma parte sem precedentes do programa de Langlands, a rede de conjecturas muitas vezes chamada de "grande teoria unificada" da matemática. A Scientific American, que descreveu o autor da publicação como um pesquisador que usa IA, informou na terça-feira que uma auditoria independente não havia encontrado erros, mas ainda estava em andamento.

A divulgação se soma a uma série de alegações feitas com auxílio de IA sobre problemas famosos, incluindo uma construção da OpenAI na física quântica que os especialistas só validaram em parte. Nos dois casos, os revisores precisam estabelecer se o teorema verificado pelo computador é aquele que interessa aos matemáticos.

As verificações continuam incompletas
A breve descrição do repositório afirma ter provado a reciprocidade de Langlands para grupos lineares gerais sobre corpos de números, além da hipótese de Riemann grande e de outros resultados. Segundo o matemático Hector Pasten, em declaração à Scientific American, essas conexões entre a teoria dos números e as formas automórficas seriam "uma ferramenta realmente valiosa, com a qual antes só podíamos sonhar".

O matemático Andrew Sutherland, do MIT, informou às 15h31 (UTC) de terça-feira que cinco das oito verificações tinham sido aprovadas e uma ainda estava em andamento. Duas não chegaram a um veredicto porque o arquivo era grande demais para um dos verificadores, e nenhuma prova havia sido rejeitada.

Esses testes comparam as provas com os enunciados formais do próprio autor, escritos na linguagem de programação Lean. Se os enunciados "dizem o que seus nomes sugerem é outra questão, que essas verificações não respondem", escreveu Sutherland.

Yang-Mills está meio resolvido
Uma questão semelhante pautou a avaliação do trabalho da OpenAI sobre Yang-Mills por um comitê de cinco membros presidido pelo Nobel David Gross. Em novembro, o grupo concluiu que o trabalho apresentado constrói uma teoria quântica de campos que satisfaz os axiomas padrão, mas afirmou que ele não prova a existência de um gap de massa. O problema do Prêmio do Milênio exige as duas coisas.

Depois, o comitê disse que o teorema formal original da OpenAI era "um pouco fraco demais" para estabelecer que a teoria era de fato Yang-Mills. O trabalho passou em testes mais rigorosos criados pelo grupo, embora o comitê tenha dito que pesquisas anteriores em que ele se baseia não receberam o devido crédito.

Entendendo a verificação de provas
O Clay Mathematics Institute, que oferece US$ 1 milhão por cada problema do Milênio, espera pelo menos dois anos após a publicação e a aceitação geral antes de conceder um prêmio, segundo um comunicado do Instituto Indiano de Tecnologia de Gandhinagar divulgado na terça-feira.

"Chegamos a um ponto em que um computador já pode nos dizer que uma prova está correta", disse Indranath Sengupta, chefe do departamento de matemática do instituto. "Mas ele ainda não consegue nos dizer o que a prova significa".

----


## TEXTO 06


Especialistas dizem que avanços da IA na matemática não substituem experimentos de física
Publicado
20 de dez. de 2026
phys.org

Relatório
Uma onda de comentários publicados nesta semana analisa o que os supostos avanços da inteligência artificial em famosos Problemas do Milênio significam para a compreensão humana e se a física teórica enfrenta uma mudança semelhante. Embora a Science tenha eleito o impacto da IA na matemática como o Avanço do Ano de 2026 em 17 de dezembro, os pesquisadores ressaltam que as alegações feitas com auxílio de IA sobre a hipótese de Riemann e as equações de Navier-Stokes ainda não são resoluções comprovadas, e que a física continua exigindo dados experimentais.

Alegações em aberto sobre os Problemas do Milênio
O debate gira em torno de duas alegações que miram os sete Problemas do Prêmio do Milênio, de US$ 1 milhão cada, definidos pelo Instituto Clay de Matemática em 2000. Até hoje, só a conjectura de Poincaré foi resolvida. Em setembro de 2026, a OpenAI informou ter obtido, com ajuda de IA, um contraexemplo para uma das formas do problema de Navier-Stokes, que trata do movimento de fluidos. Em 20 de novembro, Levent Alpöge, matemático da Anthropic, anunciou uma prova formal da hipótese de Riemann feita com auxílio de IA, com cerca de 17 milhões de linhas de código de verificação em Lean.

Em artigo publicado no The Conversation em 16 de dezembro, Garrett Mitchener, matemático do College of Charleston, observou que os especialistas ainda debatem se o trabalho da OpenAI sobre Navier-Stokes resolve o problema por completo ou se é totalmente original. Já a compreensão humana da prova de Riemann verificada em Lean pode levar muito mais tempo. Em 4 de dezembro, o Instituto Clay de Matemática classificou o anúncio sobre Riemann como "um momento de enorme significado histórico". O instituto reiterou, porém, que sua avaliação é deliberadamente sem pressa e exige um entendimento humano rigoroso.

Os limites da IA na física teórica
Comentaristas já se perguntam se a física teórica será a próxima, dada a sua base matemática. Em uma coluna publicada em 20 de dezembro no La Repubblica, em resposta a uma reportagem do The New York Times, a escritora e matemática Chiara Valerio observou que, diferentemente da matemática pura, a física não consegue avançar apenas com cálculos. Os físicos ainda dependem de observações astronômicas, de colisões em aceleradores de partículas e de outros dados experimentais para testar se teorias concorrentes descrevem com precisão o mundo físico.

Preocupações com a formação e a compreensão
Mesmo com os limites dos experimentos, Mano Singham, físico teórico aposentado da Case Western Reserve University, escreveu em 19 de dezembro que agentes de IA já estão acelerando cálculos de física. Ele citou um benchmark com 50 problemas inéditos de nível de pesquisa, no qual o GPT-6 Astra, da OpenAI, chegou a uma precisão quase perfeita. Singham alertou que delegar cálculos à IA pode prejudicar a forma como estudantes de pós-graduação aprendem a conceber novos problemas. Já Valerio argumentou que o momento obriga a sociedade a repensar a educação e o que significa ser humano.

 