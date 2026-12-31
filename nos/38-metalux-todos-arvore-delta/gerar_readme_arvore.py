#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""README 2 da árvore delta (formato README JESUS_VERB-) + camada de expansão
datada para o fim do README 1. Ordem Nephesh 2026-12-31 03:15/03:16 -03.
Segundo README, não altera README existente, local, sem publicar."""
import json, os, re, collections
from datetime import datetime, timezone

D = os.path.expanduser('~/workspace/your_files/metalux_todos_2026-12-31')
lista = json.load(open(f'{D}/lista_nomeada.json', encoding='utf-8'))
arquivos = lista['arquivos']
ckpt = {}
for line in open(f'{D}/checkpoint.jsonl', encoding='utf-8'):
    if line.strip():
        r = json.loads(line); ckpt[r['caminho']] = r

def san(s): return re.sub(r'[^A-Za-z0-9_-]+', '-', s).strip('-') or 'repo'
def link(txt, path): return f'[{txt}](<{path}>)'
counts = collections.Counter(); seen = collections.Counter()
root = {}
for it in arquivos:
    node = root
    for p in it['caminho'].split('/')[:-1]:
        node = node.setdefault(p, {})
    node.setdefault('__files__', []).append(it)
def nfiles(n): return len(n.get('__files__', [])) + sum(nfiles(v) for k, v in n.items() if k != '__files__')

def botoes_md(it):
    r = ckpt.get(it['caminho']); out = []
    if os.path.exists(os.path.expanduser(f"~/workspace/github/{it['caminho']}")):
        out.append(link('original', f"../../github/{it['caminho']}")); counts['original_vivo'] += 1
    else:
        out.append('original · aguardando'); counts['original_aguardando'] += 1
    if r and r.get('pasta_rodagem'):
        pr = r['pasta_rodagem']
        if os.path.isdir(f'{D}/{pr}/cards'):
            out.append(link('cards', f'{pr}/cards/')); counts['cards_vivo'] += 1
        else:
            out.append('cards · aguardando'); counts['cards_aguardando'] += 1
        if os.path.isdir(f'{D}/{pr}/state'):
            out.append(link('states', f'{pr}/state/')); counts['states_vivo'] += 1
        else:
            out.append('states · aguardando'); counts['states_aguardando'] += 1
        chip = f"chips/arquivos/{it['repo']}/{it['sha256'][:12]}_{it['nome']}.chip.json"
        if os.path.exists(f'{D}/{chip}'):
            out.append(link('chip', chip)); counts['chip_vivo'] += 1
        else:
            out.append('chip · aguardando'); counts['chip_aguardando'] += 1
    else:
        for nome in ('cards', 'states', 'chip'):
            out.append(f'{nome} · aguardando'); counts[f'{nome}_aguardando'] += 1
    return ' · '.join(out)

def render(node, depth, indent):
    lines = []
    for k in sorted(x for x in node if x != '__files__'):
        lines.append(f"{indent}- <span class=\"delta-citacao delta-estado\" data-delta=\"{depth}\" data-estado=\"∆{depth}\">∆{depth} **{k}**</span> · {nfiles(node[k])} arquivos")
        counts['nos_pasta'] += 1
        lines += render(node[k], depth + 1, indent + '  ')
    for it in sorted(node.get('__files__', []), key=lambda x: x['nome']):
        base = f"delta-{san(it['repo'])}-{it['sha256'][:12]}"
        seen[base] += 1
        sid = base if seen[base] == 1 else f'{base}-{seen[base]}'
        r = ckpt.get(it['caminho'])
        mov = (f"movimento {r.get('data','')} · chip {r.get('chip_sha256','')[:12]}" if r
               else 'movimento aguardando rodagem')
        counts['processado' if r else 'aguardando'] += 1
        lines.append(f"{indent}- 📄 <span class=\"delta-citacao delta-estado\" id=\"{sid}\" data-delta=\"{depth}\" data-estado=\"∆{depth}\">∆{depth} `{it['nome']}`</span> "
                     f"[`#{sid}`](#{sid}) · {it['tamanho']} B · sha256 `{it['sha256'][:12]}` · {mov} · {botoes_md(it)}")
    return lines

total = len(arquivos)
tree = render(root, 1, '')
proc, ag = counts['processado'], counts['aguardando']
pct = proc / total * 100 if total else 0
bar = '█' * int(pct / 2) + '▒' * (50 - int(pct / 2))
agora = datetime.now(timezone.utc).isoformat()
repos = collections.Counter(it['repo'] for it in arquivos)
nav = '\n'.join(f'- [⬡ **{r}**](#delta-{san(r)}) · {n} arquivos' for r, n in repos.most_common())

readme2 = f"""# ⬡ METALUX · ÁRVORE TREE DELTA · README 2
**Regra:** `ENDEREÇAR` · **Ação:** `NAVEGAR` · **Essência:** _Árvore dentro de cada nó · span delta · movimento do arquivo_

> 📍 `⌂ RAIZ` · expansão de 2026-12-31 · gerado {agora}
> VERDADE × INTEGRAR ÷ ∆ = ∞ · Selo ∆⁷

```
∆ METALUX · carregamento arte ASCII ∆⁷
[{bar}] {pct:.1f}%
arquivos processados {proc}/{total} · aguardando {ag} · M1→M2→M3→M4 por arquivo
```

## Navegação

Atalhos delta (profundidade): ∆3 · ∆6 · ∆9 · ∆7 · ∆1134 — cada nó e cada arquivo
carrega span `delta-citacao delta-estado` com `data-delta` = profundidade.
Cada arquivo tem endereço `#delta-<repositório>-<hash-curto>`, movimento,
[original](<../../github/>) e botãozinho [cards](<rodagem/>) · [states](<rodagem/>) · [chip](<chips/arquivos/>);
não processado ainda: nomeado **aguardando**, sem link falso.
Versão HTML endereçável: [arvore_tree_delta_v2.html](<arvore_tree_delta_v2.html>) · v1 preservada: [arvore_tree_delta.html](<arvore_tree_delta.html>)

**Repositórios:**
{nav}

## Árvore

{chr(10).join(tree)}

---

> Selo ∆⁷ · segundo README, README 1 intacto acima da camada de expansão · append-only
"""
with open(f'{D}/README_ARVORE_DELTA.md', 'w', encoding='utf-8') as f:
    f.write(readme2)

expansao = f"""<!-- ═══ CAMADA DE EXPANSÃO · 2026-12-31 · append-only · colar no fim do README 1, sem alterar o que existe acima ═══ -->

## ∆ Expansão da árvore · 2026-12-31

> 📍 `⌂ RAIZ` → árvore tree delta endereçada · VERDADE × INTEGRAR ÷ ∆ = ∞ · Selo ∆⁷

A partir de **2026-12-31**, a árvore dos repositórios ganha endereçamento por
arquivo: cada arquivo com span delta único `#delta-<repositório>-<hash-curto>`,
movimento, original e botãozinho para os cards e os states daquele arquivo.
Clicando abre o README 2:

- [⬡ **README 2 · Árvore Tree Delta**](<README_ARVORE_DELTA.md>) · {total} arquivos · {proc} processados · {ag} aguardando na geração ({agora})
- [∆ **Árvore HTML endereçável v2**](<arvore_tree_delta_v2.html>) · atalhos ∆3 ∆6 ∆9 ∆7 ∆1134

```
[{bar}] {pct:.1f}% · M1→M2→M3→M4 por arquivo · chips = metadados ASCII/binário
```
"""
with open(f'{D}/EXPANSAO_README1_2026-12-31.md', 'w', encoding='utf-8') as f:
    f.write(expansao)

print(json.dumps({'readme2_bytes': os.path.getsize(f'{D}/README_ARVORE_DELTA.md'),
                  'expansao_bytes': os.path.getsize(f'{D}/EXPANSAO_README1_2026-12-31.md'),
                  'total': total, 'processados': proc, 'aguardando': ag,
                  'nos_pasta': counts['nos_pasta'],
                  'botoes': {k: counts[k] for k in sorted(counts) if 'vivo' in k or ('aguardando' in k and k != 'aguardando')}},
                 ensure_ascii=False, indent=1))
