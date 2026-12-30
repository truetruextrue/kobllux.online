#!/usr/bin/env python3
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
    main()