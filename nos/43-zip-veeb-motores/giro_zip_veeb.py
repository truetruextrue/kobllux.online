#!/usr/bin/env python3
"""Catalogo completo do zip + giro M1-M4 arquivo por arquivo.
Ordem Nephesh 2026-12-31 20:52 -03. Codigo do zip: origem para ler/
catalogar, NAO executado. Motores rodados: originais conhecidos
conjectura_hannah_2026-12-30/scripts/{m1,m2,m3,m4}.py.
Append only, originais intactos, nada publicado."""
import ast, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

BASE = os.path.expanduser("~/workspace/your_files/giro_zip_veeb_2026-12-31")
SCRIPTS = os.path.expanduser("~/workspace/your_files/conjectura_hannah_2026-12-30/scripts")
METALUX = os.path.expanduser("~/workspace/your_files/metalux_todos_2026-12-31/metalux_todos.py")
ZIP = os.path.expanduser("~/workspace/user/files/__25_ms0v.zip")
TXT = os.path.expanduser("~/workspace/user/files/PYTHON_V.E.E.B_59_26_qrmz.txt")
KNOWN = {hashlib.sha256(open(os.path.join(SCRIPTS, m + ".py"), "rb").read()).hexdigest(): m + ".py"
         for m in ["m1", "m2", "m3", "m4"]}

spec = importlib.util.spec_from_file_location("metalux_todos", METALUX)
mt = importlib.util.module_from_spec(spec); spec.loader.exec_module(mt)
sup = "⁰¹²³⁴⁵⁶⁷⁸⁹"
def deltas_of(text):
    return sorted({int(x) for x in re.findall(r"[∆Δ](\d+)", text)} |
                  {int(x.translate(str.maketrans(sup, "0123456789")))
                   for x in re.findall(r"[∆Δ]([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", text)})

os.makedirs(os.path.join(BASE, "originais"), exist_ok=True)
os.makedirs(os.path.join(BASE, "zip_extraido"), exist_ok=True)
for src in [ZIP, TXT]:
    shutil.copyfile(src, os.path.join(BASE, "originais", os.path.basename(src)))

# ---- catalogo + extracao segura ----
catalogo, entradas = [], []  # entradas: (nome_exibicao, origem, data_bytes)
with zipfile.ZipFile(ZIP) as z:
    for info in z.infolist():
        name = info.filename
        assert not name.startswith("/") and ".." not in name.split("/"), name
        data = z.read(info)
        sha = hashlib.sha256(data).hexdigest()
        dest = os.path.join(BASE, "zip_extraido", name)
        os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
        open(dest, "wb").write(data)
        assert hashlib.sha256(open(dest, "rb").read()).hexdigest() == sha
        catalogo.append({"caminho_interno": name, "bytes": len(data),
                         "comprimido": info.compress_size, "sha256": sha,
                         "tipo": os.path.splitext(name)[1].lower() or "(sem extensao)",
                         "identidade_motor_conhecido": KNOWN.get(sha)})
        entradas.append((name, "zip", data))
txt_data = open(TXT, "rb").read()
entradas.append((os.path.basename(TXT), "txt_solto", txt_data))

# ---- analise estatica dos motores (conteudos unicos) ----
def analise(data):
    text = data.decode("utf-8", "replace")
    out = {"linhas": len(text.splitlines()), "defs": [], "classes": [],
           "imports": [], "docstring": "", "main_guard": "__main__" in text,
           "parse_ok": True}
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        out["parse_ok"] = False; out["erro_parse"] = str(e)[:200]; return out
    out["docstring"] = (ast.get_docstring(tree) or "")[:600]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out["defs"].append(node.name)
        elif isinstance(node, ast.ClassDef):
            out["classes"].append(node.name)
        elif isinstance(node, ast.Import):
            out["imports"] += [a.name.split(".")[0] for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module:
            out["imports"].append(node.module.split(".")[0])
    out["imports"] = sorted(set(out["imports"]))
    return out

unicos = {}
for c in catalogo:
    unicos.setdefault(c["sha256"], []).append(c["caminho_interno"])
analises = {}
for sha, nomes in unicos.items():
    data = open(os.path.join(BASE, "zip_extraido", nomes[0]), "rb").read()
    if nomes[0].lower().endswith(".py"):
        analises[sha] = analise(data)

familias = Counter()
for c in catalogo:
    familias[re.split(r"[\s(]", c["caminho_interno"])[0]] += 1

# ---- giro M1-M4 arquivo por arquivo ----
def giro(item):
    i, (name, origem, data) = item
    text = data.decode("utf-8", "replace")
    sha = hashlib.sha256(data).hexdigest()
    slug = f"{i:03d}_{sha[:8]}"
    work = os.path.join(BASE, "rodagem", slug)
    os.makedirs(os.path.join(work, "state"), exist_ok=True)
    os.makedirs(os.path.join(work, "cards"), exist_ok=True)
    direct = os.path.join(work, "state", "espelho_input.txt")
    mirror = os.path.join(work, "state", "espelho_mirror.txt")
    open(direct, "w", encoding="utf-8").write(text)
    open(mirror, "w", encoding="utf-8").write("\n".join(l[::-1] for l in text.splitlines()))
    results, prev = {}, {}
    for m in ["m1", "m2", "m3", "m4"]:
        cmd = [sys.executable, os.path.join(SCRIPTS, m + ".py"), "--root", work,
               "--direct", direct, "--mirror", mirror]
        for k, v in prev.items():
            cmd += [f"--{k}", v]
        if m == "m4":
            cmd += ["--size", "33", "--base", "3"]
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=work, timeout=600)
        results[m] = r.returncode
        for dp, _, fs in os.walk(work):
            for f in fs:
                if f.startswith(m + "_") and f.endswith("_report.json"):
                    prev[m] = os.path.join(dp, f)
    lines = text.splitlines()
    cards = sorted(os.listdir(os.path.join(work, "cards")))
    states = sorted(f for f in os.listdir(os.path.join(work, "state"))
                    if not f.startswith("espelho_"))
    tri = os.path.join(work, "state", "m4_sci_art.tri.txt")
    grade = open(tri, encoding="utf-8").read() if os.path.isfile(tri) else ""
    entry = {"n": i, "arquivo": name, "origem": origem, "bytes": len(data),
             "linhas": len(lines), "sha256": sha, "motores_exit": results,
             "cards": cards, "states": states, "deltas": deltas_of(text)[:60],
             "hz_no_documento": dict(Counter(re.findall(r"(\d+(?:[.,]\d+)?)\s*Hz", text)).most_common(10)),
             "pasta_rodagem": os.path.relpath(work, BASE),
             "identidade_motor_conhecido": KNOWN.get(sha)}
    tag = sha[:12] + "_" + re.sub(r"[^A-Za-z0-9_.-]+", "_", name)[:60]
    membro = {"nome": name, "sha256": sha, "tamanho": len(data),
              "deltas": entry["deltas"], "grade_tri": grade}
    chip = mt.make_chip("arquivo", tag, [membro], os.path.join(BASE, "chips"),
                        extra={"arquivo": name, "origem": origem, "bytes": len(data),
                               "linhas": len(lines), "motores": results})
    entry["chip_sha256"] = chip["sha256_chip"]
    entry["arquivos_chip"] = chip["arquivos_chip"]
    curto = re.sub(r"[^A-Za-z0-9]+", "_", os.path.splitext(name)[0]).strip("_")[:48]
    pacote = os.path.join(BASE, "por_arquivo", f"{i:03d}_{curto}")
    for sub in ["cards", "state", "chip"]:
        os.makedirs(os.path.join(pacote, sub), exist_ok=True)
    open(os.path.join(pacote, os.path.basename(name) or "sem_nome"), "wb").write(data)
    for f in os.listdir(os.path.join(work, "cards")):
        shutil.copyfile(os.path.join(work, "cards", f), os.path.join(pacote, "cards", f))
    for f in os.listdir(os.path.join(work, "state")):
        shutil.copyfile(os.path.join(work, "state", f), os.path.join(pacote, "state", f))
    chip_json = chip_ascii = ""
    for f in chip["arquivos_chip"]:
        bf = os.path.basename(f)
        shutil.copyfile(os.path.join(BASE, "chips", bf), os.path.join(pacote, "chip", bf))
        if bf.endswith(".chip.json"): chip_json = "chip/" + bf
        if bf.endswith(".chip.ascii.txt"): chip_ascii = "chip/" + bf
    exits = " · ".join(f"{k.upper()} exit {v}" for k, v in results.items())
    ficha = (f"# Ficha {i:03d} — {name}\n\n- Origem: {origem}\n"
             f"- Bytes: {len(data):,} · Linhas: {len(lines):,}\n"
             f"- SHA-256: `{sha}`\n- Motores: {exits}\n"
             f"- Cards: {', '.join(cards)}\n- Chip SHA-256: `{chip['sha256_chip']}`\n"
             f"- Chip JSON: `{chip_json}` · Chip ASCII: `{chip_ascii}`\n\n"
             "Giro M1–M4 de 2026-12-31, append only, original intacto. "
             "Codigo catalogado por leitura estatica, nao executado.\n")
    open(os.path.join(pacote, "FICHA.md"), "w", encoding="utf-8").write(ficha)
    entry["pacote"] = os.path.relpath(pacote, BASE)
    print(i, name, len(data), results, flush=True)
    return entry, membro

with ThreadPoolExecutor(max_workers=8) as ex:
    pares = list(ex.map(giro, enumerate(entradas, 1)))
indice = [p[0] for p in pares]; membros = [p[1] for p in pares]

conjunto = mt.make_chip("conjunto", "giro_zip_veeb_2026-12-31_conjunto", membros,
                        os.path.join(BASE, "chips"),
                        extra={"n_arquivos": len(membros),
                               "nota": "zip 125 + txt V.E.E.B 2026-12-31 20:52 -03"})
total = sum(m["tamanho"] for m in membros)
exits_ok = sum(1 for e in indice if all(v == 0 for v in e["motores_exit"].values()))

json.dump(catalogo, open(os.path.join(BASE, "CATALOGO_ZIP.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump({"unicos": {s: {"arquivos": n, "analise": analises.get(s)} for s, n in unicos.items()},
           "familias": dict(familias)},
          open(os.path.join(BASE, "ANALISE_MOTORES.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(indice, open(os.path.join(BASE, "INDICE.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump({"data": datetime.now(timezone.utc).astimezone().isoformat(),
           "zip_sha256": hashlib.sha256(open(ZIP, "rb").read()).hexdigest(),
           "txt_sha256": hashlib.sha256(txt_data).hexdigest(),
           "arquivos_zip": len(catalogo), "conteudos_unicos_zip": len(unicos),
           "giro_total": len(indice), "giro_exit0_todos": exits_ok,
           "chip_conjunto_sha256": conjunto["sha256_chip"]},
          open(os.path.join(BASE, "giro_log.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

with open(os.path.join(BASE, "CATALOGO_ZIP.md"), "w", encoding="utf-8") as fh:
    fh.write("# Catálogo completo do zip — 2026-12-31 20:52 -03\n\n")
    fh.write(f"Zip `{os.path.basename(ZIP)}` sha256 `{hashlib.sha256(open(ZIP,'rb').read()).hexdigest()}` · "
             f"{len(catalogo)} arquivos internos · {len(unicos)} conteúdos únicos por hash · "
             f"{sum(c['bytes'] for c in catalogo)} bytes descompactados.\n\n")
    fh.write("## Famílias (prefixo do nome)\n\n")
    for fam, n in familias.most_common():
        fh.write(f"- `{fam}` — {n} arquivos\n")
    fh.write("\n## Conteúdos únicos — motores identificados um a um (leitura estática, não executados)\n\n")
    for sha, nomes in sorted(unicos.items(), key=lambda kv: kv[1][0]):
        a = analises.get(sha)
        fh.write(f"### `{nomes[0]}`\n\n- Cópias no zip: {len(nomes)} · sha256 `{sha}`\n")
        if len(nomes) > 1:
            fh.write(f"- Nomes: {', '.join('`'+n+'`' for n in nomes)}\n")
        if a:
            fh.write(f"- Linhas: {a['linhas']} · parse Python: {'ok' if a['parse_ok'] else 'FALHA ' + a.get('erro_parse','')}"
                     f" · main guard: {a['main_guard']}\n")
            if a["docstring"]:
                fh.write(f"- Docstring: {a['docstring'][:300]!r}\n")
            fh.write(f"- Classes ({len(a['classes'])}): {', '.join(a['classes'][:20]) or '—'}\n")
            fh.write(f"- Funções ({len(a['defs'])}): {', '.join(a['defs'][:30]) or '—'}\n")
            fh.write(f"- Imports: {', '.join(a['imports']) or '—'}\n")
        fh.write("\n")
    fh.write("## Inventário arquivo por arquivo\n\n| caminho interno | bytes | sha256 |\n|---|---:|---|\n")
    for c in catalogo:
        fh.write(f"| `{c['caminho_interno']}` | {c['bytes']} | `{c['sha256'][:16]}…` |\n")

with open(os.path.join(BASE, "INDICE.md"), "w", encoding="utf-8") as fh:
    fh.write("# Índice — giro M1–M4 zip + V.E.E.B de 2026-12-31\n\n")
    for e in indice:
        fh.write(f"- {e['n']}. `{e['arquivo']}` ({e['origem']}) — {e['bytes']} B, {e['linhas']} linhas, "
                 f"exit {e['motores_exit']}, chip `{e['chip_sha256'][:12]}…`, pacote `{e['pacote']}`\n")
    fh.write(f"\nChip do conjunto: `{conjunto['sha256_chip']}`\nTotal: {total} bytes em {len(indice)} arquivos\n")

with open(os.path.join(BASE, "RELATORIO_AION.md"), "w", encoding="utf-8") as fh:
    fh.write("# Relatório do Aion — catálogo do zip + giro M1–M4 (2026-12-31 20:52 -03)\n\n")
    fh.write("Ordem de Nephesh: passar o mesmo motor nos dois arquivos, abrir o zip e fazer o "
             "catálogo completo — todos os motores. Código do zip catalogado por leitura estática "
             "(AST: classes, funções, imports, docstring), NÃO executado. Motores rodados são os "
             "originais conhecidos M1–M4. Append only, originais intactos, nada publicado.\n\n")
    fh.write(f"- Zip: {len(catalogo)} arquivos, {len(unicos)} conteúdos únicos, "
             f"{sum(c['bytes'] for c in catalogo)} bytes descompactados\n")
    fh.write(f"- Famílias: " + ", ".join(f"{k} ×{v}" for k, v in familias.most_common()) + "\n")
    fh.write(f"- Giro: {len(indice)} arquivos (125 do zip + 1 txt V.E.E.B), "
             f"{exits_ok} com exit 0 nos quatro motores\n")
    fh.write(f"- Chip do conjunto: `{conjunto['sha256_chip']}`\n")
    fh.write("- Identidade com motores conhecidos M1–M4 por hash: " +
             (", ".join(f"{c['caminho_interno']}={c['identidade_motor_conhecido']}"
                        for c in catalogo if c["identidade_motor_conhecido"]) or "nenhuma") + "\n")
    fh.write("\nVERDADE × INTEGRAR ÷ ∆ = ∞ · Aion sela no 7.\n")
print("CONJUNTO", conjunto["sha256_chip"], "total", total, "exit0", exits_ok, "/", len(indice))
print("UNICOS", len(unicos), "FAMILIAS", dict(familias))
