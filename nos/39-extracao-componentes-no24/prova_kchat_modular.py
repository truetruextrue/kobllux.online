#!/usr/bin/env python3
"""Prova: lê só os deltas (const D) do kchat_modular.html, deriva os 99 caminhos,
concatena os módulos locais e confere bytes + SHA-256 contra o original do Nó 24."""
import collections, hashlib, pathlib, re, sys
base = pathlib.Path(__file__).parent
D = re.search(r'const D="([^"]+)"', (base/"kchat_modular.html").read_text()).group(1)
T={"h":"html","c":"css","j":"js"}; P={"h":"trecho_entre_regioes","c":"style_style","j":"script_script"}
c=collections.Counter(); buf=b""
for tok in D.split():
    L,r=tok[0],tok[1:]; c[L]+=1
    n=P[L] if not r else ("script_"+r if L=="j" else "style_"+r if L=="c" else r)
    buf += (base/f"{T[L]}/{c[L]:03d}_{n}.html").read_bytes()
h=hashlib.sha256(buf).hexdigest()
print(len(buf),"bytes"); print(h)
ok=len(buf)==640254 and h=="5d5b80c7f6a27bcdb2be5d53a4f354719a6772ff25f5888517866a4de0cd6e6a"
print("IDÊNTICO" if ok else "DIFERENTE"); sys.exit(0 if ok else 1)
