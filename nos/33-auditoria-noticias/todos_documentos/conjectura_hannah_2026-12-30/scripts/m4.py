#!/usr/bin/env python3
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
    main()