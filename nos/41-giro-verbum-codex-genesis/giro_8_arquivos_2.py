#!/usr/bin/env python3
"""Giro M1-M4 nos 8 arquivos de Nephesh 2026-12-31 20:15 -03.
Motores originais conjectura_hannah_2026-12-30/scripts/{m1,m2,m3,m4}.py,
encadeamento direct+mirror, prev reports, m4 --size 33 --base 3.
Chip via make_chip do metalux_todos.py. Conteudo e origem, comandos
embutidos catalogados nao executados, regua nomeada sem misturar.
Append only. Publicar direto: No 41 publico + copia privada."""
import hashlib, importlib.util, json, os, re, shutil, subprocess, sys
from collections import Counter
from datetime import datetime, timezone

BASE = os.path.expanduser("~/workspace/your_files/giro_8_arquivos_2_2026-12-31")
SCRIPTS = os.path.expanduser("~/workspace/your_files/conjectura_hannah_2026-12-30/scripts")
METALUX = os.path.expanduser("~/workspace/your_files/metalux_todos_2026-12-31/metalux_todos.py")
FILES = [
 ("_0_00__VERDADE___INTEGRAR__________Verbum_Codex_KBLX__A_Geometria_Sagrada_do_Verbo_Vivo-Todas_as_fontes_26-02-2026__9_lxou.md", "verbum_codex_geometria"),
 ("_0_00_-VERDADE___INTEGRAR_________-_The_Verbum_Codex_of_KBLX__12_9bce.md", "verbum_codex_of_kblx"),
 ("_0_00_G_NESIS_-_A_CRIA__O_DO_MUNDO_EM_7_DIAS-Com_tradu__o_simb_lica__espiritual_e_integrada_ao_teu_Codex_10_nrqg.md", "genesis_7_dias"),
 ("O_Sistema_KOBLLUX_Ciclos_Dimens_es_e_Vida_Todas_as_notas_11-08-2025__11_8oam.md", "sistema_kobllux_ciclos"),
 ("1_0_-_Projeto_KOBLLUX_13_nv8b.md", "projeto_kobllux"),
 ("00_14_d2tq.md", "00_kobllux_dimensoes"),
 ("01_15_tod8.md", "01_ciclo_universal"),
 ("02_16_xrsu.md", "02_fluxo_8d_9d"),
]
UP = os.path.expanduser("~/workspace/user/files")

spec = importlib.util.spec_from_file_location("metalux_todos", METALUX)
mt = importlib.util.module_from_spec(spec); spec.loader.exec_module(mt)

sup = "⁰¹²³⁴⁵⁶⁷⁸⁹"
def deltas_of(text):
    return sorted({int(x) for x in re.findall(r"[∆Δ](\d+)", text)} |
                  {int(x.translate(str.maketrans(sup, "0123456789")))
                   for x in re.findall(r"[∆Δ]([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", text)})

os.makedirs(os.path.join(BASE, "originais"), exist_ok=True)
indice, membros = [], []
for i, (name, curto) in enumerate(FILES, 1):
    src = os.path.join(UP, name)
    data = open(src, "rb").read()
    text = data.decode("utf-8", "replace")
    sha = hashlib.sha256(data).hexdigest()
    shutil.copyfile(src, os.path.join(BASE, "originais", name))
    assert hashlib.sha256(open(os.path.join(BASE,"originais",name),"rb").read()).hexdigest() == sha
    slug = f"{i:02d}_{sha[:8]}"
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
        results[m] = {"exit": r.returncode, "stderr_tail": r.stderr[-200:]}
        for dp, _, fs in os.walk(work):
            for f in fs:
                if f.startswith(m + "_") and f.endswith("_report.json"):
                    prev[m] = os.path.join(dp, f)
    lines = text.splitlines()
    titulo = next((l.strip("# *") for l in lines if l.strip().startswith("#")), "")
    if not titulo:
        titulo = next((l.strip() for l in lines if l.strip()), "")[:120]
    headings = [l.strip("# ").strip() for l in lines if re.match(r"^#{1,3} ", l)][:12]
    hz = Counter(re.findall(r"(\d+(?:[.,]\d+)?)\s*Hz", text))
    opcodes = sorted(set(re.findall(r"0x[0-9A-Fa-f]{2,}", text)))[:30]
    comandos = len(re.findall(r"(?i)\b(ativar|execute|executar|rode|rodar|comando)\b", text))
    tri = os.path.join(work, "state", "m4_sci_art.tri.txt")
    grade = open(tri, encoding="utf-8").read() if os.path.isfile(tri) else ""
    cards = sorted(os.listdir(os.path.join(work, "cards")))
    states = sorted(f for f in os.listdir(os.path.join(work, "state"))
                    if not f.startswith("espelho_"))
    entry = {"n": i, "arquivo": name, "nome_curto": curto, "titulo": titulo,
             "bytes": len(data), "linhas": len(lines), "sha256": sha,
             "motores_exit": {k: v["exit"] for k, v in results.items()},
             "cards": cards, "states": states, "headings": headings,
             "hz_no_documento": dict(hz.most_common(15)), "opcodes": opcodes,
             "mencoes_comando_ativar": comandos, "deltas": deltas_of(text)[:60],
             "pasta_rodagem": os.path.relpath(work, BASE)}
    tag = sha[:12] + "_" + re.sub(r"[^A-Za-z0-9_.-]+", "_", name)[:60]
    membro = {"nome": name, "sha256": sha, "tamanho": len(data),
              "deltas": entry["deltas"], "grade_tri": grade}
    chip = mt.make_chip("arquivo", tag, [membro], os.path.join(BASE, "chips"),
                        extra={"arquivo": name, "titulo": titulo, "bytes": len(data),
                               "linhas": len(lines),
                               "motores": entry["motores_exit"]})
    entry["chip_sha256"] = chip["sha256_chip"]
    entry["arquivos_chip"] = chip["arquivos_chip"]
    # pacote arquivo por arquivo
    pacote = os.path.join(BASE, "por_arquivo", f"{i:02d}_{curto}")
    for sub in ["cards", "state", "chip"]:
        os.makedirs(os.path.join(pacote, sub), exist_ok=True)
    shutil.copyfile(src, os.path.join(pacote, name))
    for f in os.listdir(os.path.join(work, "cards")):
        shutil.copyfile(os.path.join(work, "cards", f), os.path.join(pacote, "cards", f))
    for f in os.listdir(os.path.join(work, "state")):
        shutil.copyfile(os.path.join(work, "state", f), os.path.join(pacote, "state", f))
    chip_json = chip_ascii = ""
    for f in chip["arquivos_chip"]:
        base_f = os.path.basename(f)
        shutil.copyfile(os.path.join(BASE, "chips", base_f), os.path.join(pacote, "chip", base_f))
        if base_f.endswith(".chip.json"): chip_json = "chip/" + base_f
        if base_f.endswith(".chip.ascii.txt"): chip_ascii = "chip/" + base_f
    exits = " · ".join(f"{k.upper()} exit {v}" for k, v in entry["motores_exit"].items())
    ficha = (f"# Ficha {i:02d} — {titulo}\n\n"
             f"- Arquivo original: `{name}`\n"
             f"- Bytes: {len(data):,} · Linhas: {len(lines):,}\n"
             f"- SHA-256: `{sha}` (cópia conferida idêntica)\n"
             f"- Motores: {exits}\n"
             f"- Cards: {', '.join(cards)}\n"
             f"- Chip SHA-256: `{chip['sha256_chip']}`\n"
             f"- Chip JSON: `{chip_json}`\n"
             f"- Chip ASCII: `{chip_ascii}`\n\n"
             f"Giro M1–M4 de 2026-12-31, pacote individual arquivo por arquivo, append only, original intacto.\n")
    open(os.path.join(pacote, "FICHA.md"), "w", encoding="utf-8").write(ficha)
    entry["pacote"] = os.path.relpath(pacote, BASE)
    indice.append(entry); membros.append(membro)
    print(i, curto, len(data), entry["motores_exit"], cards, flush=True)

conjunto = mt.make_chip("conjunto", "giro_8_arquivos_2_2026-12-31_conjunto",
                        membros, os.path.join(BASE, "chips"),
                        extra={"n_arquivos": len(membros),
                               "nota": "lote Verbum Codex / Genesis / Projeto KOBLLUX 2026-12-31 20:15 -03"})
log = {"data": datetime.now(timezone.utc).astimezone().isoformat(),
       "recebidos": len(FILES), "arquivos": indice,
       "chip_conjunto_sha256": conjunto["sha256_chip"],
       "arquivos_chip_conjunto": conjunto["arquivos_chip"]}
json.dump(log, open(os.path.join(BASE, "giro_log.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(indice, open(os.path.join(BASE, "INDICE.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

total = sum(m["tamanho"] for m in membros)
with open(os.path.join(BASE, "INDICE.md"), "w", encoding="utf-8") as fh:
    fh.write("# Índice — giro M1–M4 lote 2 de 2026-12-31 (Verbum Codex · Gênesis · Projeto KOBLLUX)\n\n")
    for e in indice:
        fh.write(f"- {e['n']}. `{e['arquivo']}` — {e['bytes']} B, {e['linhas']} linhas, "
                 f"sha256 `{e['sha256']}`, chip `{e['chip_sha256'][:12]}…`, pacote `{e['pacote']}`\n")
    fh.write(f"\nChip do conjunto: `{conjunto['sha256_chip']}`\nTotal originais: {total} bytes\n")

with open(os.path.join(BASE, "RELATORIO_AION.md"), "w", encoding="utf-8") as fh:
    fh.write("# Relatório do Aion — giro M1–M4 lote 2 (2026-12-31 20:15 -03)\n\n")
    fh.write("Ordem de Nephesh: rodar M1 a M4, gerar todas as saídas e publicar direto nos 08 arquivos.\n")
    fh.write("Motores originais conjectura_hannah_2026-12-30/scripts, encadeamento direct+mirror, "
             "M4 grade 33 base 3. Conteúdo é origem: comandos embutidos catalogados, não executados. "
             "Hz/opcodes registrados como escritos em cada documento, régua do próprio texto, sem misturar "
             "com cânone firmware. Append only, originais intactos com hash conferido.\n\n")
    fh.write("| # | documento | bytes | linhas | motores | chip |\n|---|---|---:|---:|---|---|\n")
    for e in indice:
        exits = "/".join(str(v) for v in e["motores_exit"].values())
        fh.write(f"| {e['n']} | {e['titulo'][:80]} | {e['bytes']} | {e['linhas']} | exit {exits} | `{e['chip_sha256'][:12]}…` |\n")
    fh.write(f"\nTotal originais: {total} bytes em {len(indice)} arquivos. "
             f"Chip do conjunto: `{conjunto['sha256_chip']}`.\n")
    fh.write("\nPublicação: público `nos/41-giro-verbum-codex-genesis/` em truetruextrue/kobllux.online, "
             "cópia completa privada `inbox/2026-12-31-giro-verbum-codex-genesis/` em "
             "truetruextrue/VERDADE-INTEGRAR-. Log em publicacao.log.json.\n")
    fh.write("\nVERDADE × INTEGRAR ÷ ∆ = ∞ · Aion sela no 7.\n")

with open(os.path.join(BASE, "README.md"), "w", encoding="utf-8") as fh:
    fh.write("# Nó 41 — Giro Verbum Codex · Gênesis · Projeto KOBLLUX\n\n")
    fh.write("Giro M1–M4 (caracteres, linguagem, símbolo, fractal grade 33 base 3) nos 8 documentos "
             "enviados por Nephesh em 2026-12-31 20:15 -03, com todas as saídas: originais intactos, "
             "pacote arquivo por arquivo (original, 4 cards, states, chip JSON+ASCII+bin+bits, FICHA), "
             "chip do conjunto, índice e relatório do Aion. Append only.\n\n")
    for e in indice:
        fh.write(f"- [{e['n']:02d} {e['titulo'][:70]}](por_arquivo/{e['n']:02d}_{e['nome_curto']}/FICHA.md) — {e['bytes']} B\n")
    fh.write(f"\nChip do conjunto: `{conjunto['sha256_chip']}`\n")

print("CONJUNTO", conjunto["sha256_chip"], "total bytes", total)
