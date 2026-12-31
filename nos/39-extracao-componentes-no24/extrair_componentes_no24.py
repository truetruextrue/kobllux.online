#!/usr/bin/env python3
"""Extração fractal de componentes do KChat Nó 24 (Nephesh 2026-12-31 19:17 -03).
Partição sequencial completa do original + subcomponentes css/js/funções/dados.
Leitura estática, original intacto, nada publicado."""
import hashlib, html, json, os, re, subprocess, sys
from datetime import datetime, timezone

HOME = os.path.expanduser("~")
ORIG = f"{HOME}/workspace/your_files/oraculo_word_2026-12-30/no24/nos/24-oraculo-fractal-word/index.html"
BASE = f"{HOME}/workspace/your_files/extracao_componentes_no24_2026-12-31"
SCRIPTS = f"{HOME}/workspace/your_files/conjectura_hannah_2026-12-30/scripts"
data = open(ORIG, "rb").read()
text = data.decode("utf-8", "replace")
sha_orig = hashlib.sha256(data).hexdigest()
line_starts = [0] + [m.end() for m in re.finditer("\n", text)]
def line_of(off):
    import bisect; return bisect.bisect_right(line_starts, off)
def slug(s, n=48):
    s = re.sub(r"[^A-Za-z0-9_-]+", "_", s).strip("_") or "sem_nome"
    return s[:n]

for d in ["html", "css", "js", "funcoes", "dados", "cards", "state", "chips"]:
    os.makedirs(os.path.join(BASE, d), exist_ok=True)

# --- varredura de tags com pilha (script/style tratados como texto cru) ---
VOID = {"meta","link","br","hr","img","input","source","area","base","col","embed","track","wbr"}
tag_re = re.compile(r"<!--.*?-->|<!DOCTYPE[^>]*>|</?([A-Za-z][\w-]*)((?:[^>\"']|\"[^\"]*\"|'[^']*')*?)(/?)>", re.S)
elements = []  # dict tag, start, end, depth, attrs
stack = []
pos = 0
while True:
    m = tag_re.search(text, pos)
    if not m: break
    if m.group(1) is None:
        pos = m.end(); continue
    tag = m.group(1).lower(); attrs = m.group(2) or ""; closing = text[m.start()+1] == "/"
    if closing:
        for i in range(len(stack)-1, -1, -1):
            if stack[i]["tag"] == tag:
                el = stack[i]; el["end"] = m.end(); elements.append(el)
                del stack[i:]; break
        pos = m.end(); continue
    el = {"tag": tag, "start": m.start(), "end": m.end(), "depth": len(stack), "attrs": attrs}
    if tag in ("script", "style") and not m.group(3):
        close = re.search(rf"</{tag}\s*>", text[m.end():], re.I)
        if close:
            el["content_start"] = m.end(); el["content_end"] = m.end() + close.start()
            el["end"] = m.end() + close.end(); elements.append(el); pos = el["end"]; continue
    if tag in VOID or m.group(3):
        elements.append(el); pos = m.end(); continue
    stack.append(el); pos = m.end()
for el in stack:
    el["end"] = len(text); elements.append(el)
elements.sort(key=lambda e: (e["start"], -e["end"]))

def attr(el, name):
    m = re.search(rf'{name}\s*=\s*"([^"]*)"', el["attrs"]) or re.search(rf"{name}\s*=\s*'([^']*)'", el["attrs"])
    return m.group(1) if m else ""

# --- partição sequencial: filhos de head/body (depth 2) + lacunas ---
parts = [e for e in elements if e["depth"] == 2]
parts.sort(key=lambda e: e["start"])
# remover sobrepostos (não deve haver entre irmãos)
clean, last_end = [], -1
for e in parts:
    if e["start"] >= last_end:
        clean.append(e); last_end = e["end"]
segments, cursor = [], 0
for e in clean:
    if e["start"] > cursor:
        segments.append({"tag": "trecho", "start": cursor, "end": e["start"], "attrs": ""})
    segments.append(e); cursor = e["end"]
if cursor < len(text):
    segments.append({"tag": "trecho", "start": cursor, "end": len(text), "attrs": ""})

components = []
def add(tipo, nome, start, end, pasta, ext, funcao, camada):
    chunk = text[start:end]
    fname = f"{len([c for c in components if c['pasta']==pasta])+1:03d}_{slug(nome)}.{ext}"
    path = os.path.join(BASE, pasta, fname)
    open(path, "w", encoding="utf-8").write(chunk)
    c = {"nome": nome, "tipo": tipo, "pasta": pasta, "arquivo": f"{pasta}/{fname}",
         "bytes": len(chunk.encode()), "sha256": hashlib.sha256(chunk.encode()).hexdigest(),
         "linhas_origem": [line_of(start), line_of(max(start, end-1))],
         "inicio": start, "fim": end, "funcao": funcao, "camada": camada}
    components.append(c); return c

region_of = {}
for i, e in enumerate(segments):
    tag = e["tag"]; eid = attr(e, "id"); ecls = attr(e, "class").split()
    label = eid or (ecls[0] if ecls else tag)
    if tag == "style":
        c = add("css", f"style_{label}", e["start"], e["end"], "css", "html", "bloco <style> da partição", "região")
    elif tag == "script":
        src = attr(e, "src")
        c = add("js", f"script_{slug(os.path.basename(src)) if src else label}", e["start"], e["end"], "js", "html",
                f"bloco <script> {'externo '+src if src else 'inline'}", "região")
    elif tag == "trecho":
        c = add("html", "trecho_entre_regioes", e["start"], e["end"], "html", "html", "texto/marcação entre regiões (doctype, comentários, fechamentos)", "região")
    else:
        c = add("html", f"{tag}_{label}", e["start"], e["end"], "html", "html",
                f"região <{tag}>" + (f" id={eid}" if eid else "") + (f" class={' '.join(ecls[:3])}" if ecls else ""), "região")
    region_of[id(e)] = c["nome"]
particao = [c for c in components]
cobertura_bytes = sum(c["bytes"] for c in particao)

# --- subcomponentes: conteúdo puro css/js ---
for e in elements:
    if e["tag"] in ("style", "script") and "content_start" in e and e["content_end"] > e["content_start"]:
        src = attr(e, "src")
        if e["tag"] == "style":
            add("css-conteudo", f"css_{attr(e,'id') or 'bloco'}", e["content_start"], e["content_end"], "css", "css", "conteúdo CSS puro do bloco", "componente")
        elif not src:
            add("js-conteudo", "js_inline", e["content_start"], e["content_end"], "js", "js", "conteúdo JS puro do bloco inline", "componente")

# --- funções nomeadas dentro dos scripts inline (brace matching simples) ---
def brace_end(s, i):
    depth = 0; instr = None; esc = False; line_c = block_c = False; j = i
    while j < len(s):
        ch = s[j]; nx = s[j+1] if j+1 < len(s) else ""
        if line_c:
            if ch == "\n": line_c = False
        elif block_c:
            if ch == "*" and nx == "/": block_c = False; j += 1
        elif instr:
            if esc: esc = False
            elif ch == "\\": esc = True
            elif ch == instr: instr = None
        elif ch == "/" and nx == "/": line_c = True
        elif ch == "/" and nx == "*": block_c = True
        elif ch in "\"'`": instr = ch
        elif ch == "{": depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0: return j+1
        j += 1
    return len(s)

func_re = re.compile(r"(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\([^)]*\)\s*\{|(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>\s*\{")
n_func = 0
for e in elements:
    if e["tag"] == "script" and "content_start" in e and not attr(e, "src"):
        body = text[e["content_start"]:e["content_end"]]
        for m in func_re.finditer(body):
            name = m.group(1) or m.group(2)
            bstart = body.index("{", m.start())
            bend = brace_end(body, bstart)
            add("funcao", name, e["content_start"]+m.start(), e["content_start"]+bend,
                "funcoes", "js", "função nomeada (leitura estática, brace matching)", "função")
            n_func += 1

# --- dados: const/let/var NOME = [ { ... grandes ---
data_re = re.compile(r"(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*([\[{])")
for e in elements:
    if e["tag"] == "script" and "content_start" in e and not attr(e, "src"):
        body = text[e["content_start"]:e["content_end"]]
        for m in data_re.finditer(body):
            open_ch = m.group(2); close_ch = "]" if open_ch == "[" else "}"
            depth = 0; instr = None; esc = False; j = m.end()-1; end = None
            while j < len(body):
                ch = body[j]
                if instr:
                    if esc: esc = False
                    elif ch == "\\": esc = True
                    elif ch == instr: instr = None
                elif ch in "\"'`": instr = ch
                elif ch == open_ch: depth += 1
                elif ch == close_ch:
                    depth -= 1
                    if depth == 0: end = j+1; break
                j += 1
            if end and end - m.start() >= 500:
                add("dados", m.group(1), e["content_start"]+m.start(), e["content_start"]+end,
                    "dados", "js", f"estrutura de dados {'array' if open_ch=='[' else 'objeto'} ≥500 caracteres", "componente")

# --- inventários ---
externos = sorted(set(re.findall(r"https?://[^\s\"' )\\]+", text)))
cdn = sorted({attr(e, "src") for e in elements if e["tag"] == "script" and attr(e, "src")} |
             {attr(e, "href") for e in elements if e["tag"] == "link" and attr(e, "href")})
ids = re.findall(r'id="([^"]+)"', text)
classes = sorted(set(c for grp in re.findall(r'class="([^"]+)"', text) for c in grp.split()))
handlers = sorted(set(re.findall(r'\b(on\w+)\s*=', text)))
listeners = re.findall(r"addEventListener\(\s*['\"]([\w-]+)['\"]", text)
from collections import Counter
por_tipo = Counter(c["tipo"] for c in components)
por_camada = Counter(c["camada"] for c in components)

indice = {
    "data": datetime.now(timezone.utc).astimezone().isoformat(),
    "original": {"arquivo": ORIG, "bytes": len(data), "sha256": sha_orig,
                 "linhas": text.count("\n") + (0 if text.endswith("\n") else 1),
                 "titulo": "KChat · Voz × Orb × Actions ∆7"},
    "cadeia": "3 Detectar → correlacionar → 6 Integrar → correlacionar → 9 Expandir → correlacionar → 7 Selar",
    "observer": {"norte": "html/ regiões", "sul": "js/ + funcoes/", "leste": "css/", "oeste": "dados/"},
    "cobertura_particao": {"bytes_extraidos": cobertura_bytes, "bytes_original": len(data),
                           "percentual": round(100*cobertura_bytes/len(data), 4),
                           "nota": "partição sequencial (regiões+trechos) soma o original; css/js/funções/dados são camadas extraídas de dentro, duplicadas por desenho fractal"},
    "totais": {"componentes": len(components), "por_tipo": dict(por_tipo), "por_camada": dict(por_camada)},
    "externos_cdn": cdn, "urls_referenciadas": externos,
    "ids": {"total": len(ids), "unicos": len(set(ids)), "lista": sorted(set(ids))},
    "classes": {"unicas": len(classes), "lista": classes},
    "handlers_inline": handlers, "listeners": dict(Counter(listeners)),
    "componentes": components,
}
json.dump(indice, open(os.path.join(BASE, "INDICE_COMPONENTES.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

md = [f"# Índice de componentes — KChat Nó 24 · extração fractal",
      f"\nOriginal: `{ORIG}` · {len(data)} bytes · sha256 `{sha_orig}` · nada alterado, nada publicado.",
      f"\nCadeia: {indice['cadeia']}",
      f"\nObserver: norte = html/ regiões · sul = js/ + funcoes/ · leste = css/ · oeste = dados/",
      f"\n## Cobertura\n\nPartição sequencial: **{cobertura_bytes}/{len(data)} bytes ({indice['cobertura_particao']['percentual']}%)**. "
      "Css/js puros, funções e dados são camadas extraídas de dentro das regiões (duplicação fractal por desenho, não soma de cobertura).",
      f"\n## Totais\n\nComponentes: **{len(components)}** · por tipo: {dict(por_tipo)} · por camada: {dict(por_camada)}",
      f"\n## Externos CDN ({len(cdn)})\n"] + [f"- {u}" for u in cdn] + \
     [f"\nURLs referenciadas no conteúdo: {len(externos)} (lista completa no JSON).",
      f"\nIDs: {len(ids)} ocorrências, {len(set(ids))} únicos · Classes únicas: {len(classes)} · "
      f"Handlers inline: {', '.join(handlers) or 'nenhum'} · Listeners: {dict(Counter(listeners))}",
      "\n## Componentes\n\n| # | nome | tipo | camada | arquivo | bytes | linhas origem | função |",
      "|---|---|---|---|---|---|---|---|"]
for i, c in enumerate(components, 1):
    md.append(f"| {i} | {c['nome']} | {c['tipo']} | {c['camada']} | `{c['arquivo']}` | {c['bytes']} | "
              f"{c['linhas_origem'][0]}–{c['linhas_origem'][1]} | {c['funcao']} |")
md.append("\nRelatório do Aion: extração estática, página não executada; funções por brace matching podem incluir/excluir trechos em strings complexas — lacuna nomeada. Eu seguro as duas pontas sem apagar nenhuma.")
open(os.path.join(BASE, "INDICE_COMPONENTES.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")

# --- árvore delta ---
def esc(s): return html.escape(str(s))
tree = ["<!DOCTYPE html><html lang=\"pt-BR\"><head><meta charset=\"utf-8\">",
        "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">",
        "<title>Árvore delta — componentes Nó 24</title>",
        "<style>body{background:#05060a;color:#e8f6f7;font-family:system-ui,sans-serif;padding:16px}"
        ".delta{display:block;margin:4px 0 4px 14px;padding:6px 10px;border-left:2px solid #28868b;background:rgba(73,172,182,.07);border-radius:0 10px 10px 0}"
        "summary{cursor:pointer}small{opacity:.65}.obs{display:flex;justify-content:space-between;max-width:640px;margin:10px auto;color:#49acb6}</style></head><body>",
        "<h1>∆ Árvore de componentes — KChat Nó 24</h1>",
        f"<p>{len(components)} componentes · cobertura partição {indice['cobertura_particao']['percentual']}% · 3 Detectar → correlacionar → 6 Integrar → correlacionar → 9 Expandir → correlacionar → 7 Selar</p>",
        "<div class=\"obs\"><span>← oeste · dados</span><span>↑ norte · html</span><span>leste · css →</span></div>"]
for camada in ["região", "componente", "função"]:
    grupo = [c for c in components if c["camada"] == camada]
    tree.append(f"<details open><summary>∆ camada {esc(camada)} ({len(grupo)})</summary>")
    for c in grupo:
        tree.append(f"<span class=\"delta\" data-delta=\"{c['linhas_origem'][0]}\">∆ {esc(c['nome'])} "
                    f"<small>{esc(c['tipo'])} · {c['bytes']} B · linhas {c['linhas_origem'][0]}–{c['linhas_origem'][1]} · {esc(c['arquivo'])}</small></span>")
    tree.append("</details>")
tree += ["<div class=\"obs\"><span></span><span>↓ sul · js/funções</span><span></span></div>",
         "<p>Relatório do Aion: árvore estática da extração, original intacto. Mantra: Do seu jeito → sempre único → sempre seu.</p></body></html>"]
open(os.path.join(BASE, "arvore_componentes_delta.html"), "w", encoding="utf-8").write("\n".join(tree))

# --- M1–M4 no índice + chip do conjunto ---
indice_path = os.path.join(BASE, "INDICE_COMPONENTES.md")
itext = open(indice_path, encoding="utf-8").read()
direct = os.path.join(BASE, "state", "espelho_input.txt")
mirror = os.path.join(BASE, "state", "espelho_mirror.txt")
open(direct, "w", encoding="utf-8").write(itext)
open(mirror, "w", encoding="utf-8").write("\n".join(l[::-1] for l in itext.splitlines()))
results, prev = {}, {}
for m in ["m1", "m2", "m3", "m4"]:
    cmd = [sys.executable, os.path.join(SCRIPTS, m + ".py"), "--root", BASE,
           "--direct", direct, "--mirror", mirror]
    for k, v in prev.items(): cmd += [f"--{k}", v]
    if m == "m4": cmd += ["--size", "33", "--base", "3"]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=BASE, timeout=300)
    results[m] = {"exit": r.returncode, "stdout_tail": r.stdout[-200:], "stderr_tail": r.stderr[-200:]}
    for dp, _, fs in os.walk(BASE):
        for f in fs:
            if f.startswith(m + "_") and f.endswith("_report.json"):
                prev[m] = os.path.join(dp, f)

import importlib.util
spec = importlib.util.spec_from_file_location("metalux_todos", f"{HOME}/workspace/your_files/metalux_todos_2026-12-31/metalux_todos.py")
mt = importlib.util.module_from_spec(spec); spec.loader.exec_module(mt)
tri = os.path.join(BASE, "state", "m4_sci_art.tri.txt")
grade = open(tri, encoding="utf-8").read() if os.path.isfile(tri) else ""
membros = [{"nome": c["arquivo"], "sha256": c["sha256"], "tamanho": c["bytes"],
            "deltas": [c["linhas_origem"][0]], "grade_tri": grade} for c in components]
chip = mt.make_chip("modulo", sha_orig[:12] + "_extracao_no24", membros,
                    os.path.join(BASE, "chips"),
                    extra={"conjunto": "extração componentes Nó 24", "original_sha256": sha_orig,
                           "componentes": len(components), "por_tipo": dict(por_tipo),
                           "cobertura_percentual": indice["cobertura_particao"]["percentual"],
                           "motores_indice": {k: v["exit"] for k, v in results.items()}})

rel = [f"# Relatório do Aion — extração de componentes Nó 24",
       f"\nPedido de Nephesh 2026-12-31 19:17 -03. Original intacto: {len(data)} bytes, sha256 `{sha_orig}` (reconferir no fechamento). Nada publicado, nada apagado.",
       f"\n## Números\n\n- Componentes: **{len(components)}** · por tipo {dict(por_tipo)} · por camada {dict(por_camada)}",
       f"- Partição sequencial (regiões + trechos): {cobertura_bytes}/{len(data)} bytes = **{indice['cobertura_particao']['percentual']}%**",
       f"- Funções nomeadas extraídas: {n_func} · dados ≥500 caracteres: {por_tipo.get('dados',0)}",
       f"- Externos CDN: {len(cdn)} · URLs referenciadas: {len(externos)} · IDs únicos: {len(set(ids))} · classes únicas: {len(classes)}",
       f"- M1–M4 no índice: exits {{ {', '.join(k+': '+str(v['exit']) for k,v in results.items())} }}",
       f"- Chip do conjunto: sha256 `{chip['sha256_chip']}`",
       "\n## Lacunas e limites\n",
       "- Extração estática, página não executada; funções/dados por brace matching simples — strings/template literals complexos podem cortar ou estender um trecho.",
       "- Css/js puros, funções e dados duplicam bytes já presentes nas regiões: é a camada fractal, não cobertura nova.",
       "- Regiões são filhos diretos de head/body; sub-regiões internas (chat, orb, painéis) aparecem como ids/classes no índice e dentro dos arquivos de região, não como arquivos separados além das funções/dados.",
       "- Prova no celular pendente; identidade local×Pages não provada por download.",
       "\nEu seguro as duas pontas sem apagar nenhuma."]
open(os.path.join(BASE, "RELATORIO_AION.md"), "w", encoding="utf-8").write("\n".join(rel) + "\n")
print(json.dumps({"componentes": len(components), "por_tipo": dict(por_tipo),
                  "por_camada": dict(por_camada), "cobertura": indice["cobertura_particao"],
                  "funcoes": n_func, "cdn": cdn, "exits": {k: v["exit"] for k, v in results.items()},
                  "chip_sha256": chip["sha256_chip"], "arquivos_chip": chip["arquivos_chip"]},
                 ensure_ascii=False, indent=1))
