#!/usr/bin/env python3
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
    main()