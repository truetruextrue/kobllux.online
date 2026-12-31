#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Árvore tree delta v2 — endereçamento por arquivo (ordem Nephesh 2026-12-31 03:15 -03).
Cada arquivo: span id único #delta-<repo>-<hash-curto>, movimento, botões
[original] [cards M1-M4] [states] [chip] com caminhos relativos reais;
não processado: botão nomeado aguardando, sem link falso. Append-only: v1 preservada."""
import json, os, re, html, collections
from datetime import datetime, timezone

D = os.path.expanduser('~/workspace/your_files/metalux_todos_2026-12-31')
lista = json.load(open(f'{D}/lista_nomeada.json', encoding='utf-8'))
arquivos = lista['arquivos']
ckpt = {}
for line in open(f'{D}/checkpoint.jsonl', encoding='utf-8'):
    line = line.strip()
    if line:
        r = json.loads(line)
        ckpt[r['caminho']] = r

def san(s): return re.sub(r'[^A-Za-z0-9_-]+', '-', s).strip('-') or 'repo'
def esc(s): return html.escape(str(s), quote=True)
def url(p): return esc(p.replace('%', '%25').replace('#', '%23').replace('?', '%3F').replace(' ', '%20'))

counts = collections.Counter()
seen_ids = collections.Counter()

# árvore: dict aninhado; folha = item
root = {}
for it in arquivos:
    parts = it['caminho'].split('/')
    node = root
    for p in parts[:-1]:
        node = node.setdefault(p, {})
    node.setdefault('__files__', []).append(it)

def nfiles(node):
    return len(node.get('__files__', [])) + sum(nfiles(v) for k, v in node.items() if k != '__files__')

def botoes(it):
    """Retorna HTML dos botões e atualiza contadores vivos/aguardando por tipo."""
    r = ckpt.get(it['caminho'])
    out = []
    # original: caminho real em ~/workspace/github, relativo a este HTML
    orig = f"../../github/{it['caminho']}"
    if os.path.exists(os.path.expanduser(f"~/workspace/github/{it['caminho']}")):
        out.append(f'<a class="btn" href="{url(orig)}">original</a>'); counts['original_vivo'] += 1
    else:
        out.append('<span class="btn aguardando">original · aguardando</span>'); counts['original_aguardando'] += 1
    if r and r.get('pasta_rodagem'):
        pr = r['pasta_rodagem']
        cards = ['M1_CHARS_CARD.md', 'M2_LANG_CARD.md', 'M3_SYMBOL_CARD.md', 'M4_FRACTAL_CARD.md']
        vivos = [c for c in cards if os.path.exists(f"{D}/{pr}/cards/{c}")]
        if vivos:
            links = ' '.join(f'<a class="btn" href="{url(pr + "/cards/" + c)}">{c.split("_")[0]}</a>' for c in vivos)
            out.append(f'<span class="grupo">cards {links}</span>'); counts['cards_vivo'] += 1
        else:
            out.append('<span class="btn aguardando">cards M1-M4 · aguardando</span>'); counts['cards_aguardando'] += 1
        if os.path.isdir(f"{D}/{pr}/state"):
            out.append(f'<a class="btn" href="{url(pr + "/state/")}">states</a>'); counts['states_vivo'] += 1
        else:
            out.append('<span class="btn aguardando">states · aguardando</span>'); counts['states_aguardando'] += 1
        chip = f"chips/arquivos/{it['repo']}/{it['sha256'][:12]}_{it['nome']}.chip.json"
        chip_ascii = chip.replace('.chip.json', '.chip.ascii.txt')
        if os.path.exists(f"{D}/{chip}"):
            out.append(f'<a class="btn" href="{url(chip)}">chip</a>')
            if os.path.exists(f"{D}/{chip_ascii}"):
                out.append(f'<a class="btn" href="{url(chip_ascii)}">chip ASCII</a>')
            counts['chip_vivo'] += 1
        else:
            out.append('<span class="btn aguardando">chip · aguardando</span>'); counts['chip_aguardando'] += 1
    else:
        for nome, chave in [('cards M1-M4', 'cards'), ('states', 'states'), ('chip', 'chip')]:
            out.append(f'<span class="btn aguardando">{nome} · aguardando</span>')
            counts[f'{chave}_aguardando'] += 1
    return ' '.join(out)

def folha(it, depth):
    base = f"delta-{san(it['repo'])}-{it['sha256'][:12]}"
    seen_ids[base] += 1
    sid = base if seen_ids[base] == 1 else f"{base}-{seen_ids[base]}"
    r = ckpt.get(it['caminho'])
    if r:
        motores = ' '.join(f"{k.upper()}:{(v or {}).get('exit')}" for k, v in (r.get('motores') or {}).items()) or 'binário · chip por hash'
        mov = f"movimento {r.get('data','')} · {motores} · deltas {len(r.get('deltas', []))} · chip {r.get('chip_sha256','')[:12]}"
        estado = 'processado'
    else:
        mov = 'movimento aguardando rodagem'
        estado = 'aguardando'
    counts[f'arquivo_{estado}'] += 1
    return (f'<li class="arq" data-depth="{depth}">'
            f'<span class="delta-citacao delta-estado" id="{sid}" data-delta="{depth}" '
            f'data-estado="∆{depth}" title="{esc(it["caminho"])} · {it["tamanho"]} B · sha256 {it["sha256"]} · {esc(mov)}">'
            f'∆{depth} {esc(it["nome"])}</span> '
            f'<a class="addr" href="#{sid}">#{sid}</a> '
            f'<small>{esc(mov)}</small><br>{botoes(it)}</li>')

def render(node, depth):
    parts = []
    for k in sorted(x for x in node if x != '__files__'):
        sub = node[k]
        parts.append(
            f'<li data-depth="{depth}"><details>'
            f'<summary><span class="delta-citacao delta-estado" data-delta="{depth}" data-estado="∆{depth}">'
            f'∆{depth} {esc(k)}</span> <small>{nfiles(sub)} arquivos</small></summary>'
            f'<ul>{render(sub, depth + 1)}</ul></details></li>')
        counts['nos_pasta'] += 1
    for it in sorted(node.get('__files__', []), key=lambda x: x['nome']):
        parts.append(folha(it, depth))
    return ''.join(parts)

tree = render(root, 1)
total = len(arquivos)
proc = counts['arquivo_processado']
pct = proc / total * 100 if total else 0
bar = '█' * int(pct / 2) + '▒' * (50 - int(pct / 2))
agora = datetime.now(timezone.utc).isoformat()
atalhos = ''.join(f'<button onclick="prof({n})">∆{n}</button>' for n in [3, 6, 9, 7])
html_doc = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>∆ METALUX · árvore tree delta v2 · endereçamento ∆⁷</title>
<style>
body{{font-family:system-ui,sans-serif;margin:12px;line-height:1.45}}
ul{{list-style:none;padding-left:16px;border-left:1px dotted #888}}
li{{margin:4px 0}} summary{{cursor:pointer}}
.delta-citacao{{font-weight:600}} .addr{{font-size:.75em;opacity:.7}}
.btn{{display:inline-block;border:1px solid #888;border-radius:10px;padding:0 8px;margin:2px 2px 2px 0;text-decoration:none;font-size:.85em}}
.aguardando{{opacity:.55;border-style:dashed}} small{{opacity:.75}}
pre{{white-space:pre-wrap;word-break:break-all}}
.barra{{position:sticky;top:0;background:Canvas;padding:8px 0;z-index:2}}
.barra button{{margin-right:6px;padding:4px 12px;border-radius:12px}}
</style></head><body>
<h1>∆ METALUX · árvore tree delta v2 · endereçamento</h1>
<p>Raiz KOBLLUX ∞ · árvore dentro de cada nó, profundidade real, sempre com span.
Cada arquivo tem endereço <code>#delta-&lt;repositório&gt;-&lt;hash-curto&gt;</code>,
movimento, original e botãozinho para cards e states. Gerado {agora}.</p>
<pre>∆ METALUX · carregamento arte ASCII ∆⁷
[{bar}] {pct:.1f}%
arquivos processados {proc}/{total} · M1→M2→M3→M4 por arquivo
VERDADE × INTEGRAR ÷ ∆ = ∞</pre>
<div class="barra">Atalhos delta (profundidade): {atalhos}
<button onclick="prof(1134)">∆1134 · todos</button></div>
<ul>{tree}</ul>
<p><small>Selo ∆⁷ · v1 preservada em arvore_tree_delta.html · append-only</small></p>
<script>
function prof(n){{
  document.querySelectorAll('details').forEach(function(d){{
    var li=d.parentElement, depth=parseInt(li.dataset.depth||'0',10);
    d.open = (n>=1134) ? true : (depth < n);
  }});
}}
if(location.hash){{var t=document.querySelector(location.hash);
  if(t){{var p=t;while(p){{if(p.tagName==='DETAILS')p.open=true;p=p.parentElement;}}
  t.scrollIntoView();t.style.background='#ffe58a';}}}}
</script></body></html>"""

out = f'{D}/arvore_tree_delta_v2.html'
with open(out, 'w', encoding='utf-8') as f:
    f.write(html_doc)
print(json.dumps({'arquivo': out, 'bytes': os.path.getsize(out), 'total': total,
                  'processados': proc, 'aguardando': counts['arquivo_aguardando'],
                  'nos_pasta': counts['nos_pasta'],
                  'botoes': {k: counts[k] for k in sorted(counts) if 'vivo' in k or 'aguardando' in k and 'arquivo' not in k},
                  'ids_duplicados_corrigidos': sum(1 for v in seen_ids.values() if v > 1)}, ensure_ascii=False, indent=1))
