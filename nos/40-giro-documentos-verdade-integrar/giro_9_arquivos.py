#!/usr/bin/env python3
"""Giro M1-M4 nos arquivos do lote de Nephesh 2026-12-31 20:09 -03.
Pedidos 09, chegaram 8 (conferido uploads). Motores originais
conjectura_hannah_2026-12-30/scripts/{m1,m2,m3,m4}.py, encadeamento
direct+mirror, prev reports, m4 --size 33 --base 3. Chip via make_chip
do metalux_todos.py. Conteudo e origem, comandos embutidos catalogados
nao executados. Append only, nada publicado."""
import hashlib, importlib.util, json, os, re, shutil, subprocess, sys
from collections import Counter
from datetime import datetime, timezone

BASE = os.path.expanduser("~/workspace/your_files/giro_9_arquivos_2026-12-31")
SCRIPTS = os.path.expanduser("~/workspace/your_files/conjectura_hannah_2026-12-30/scripts")
METALUX = os.path.expanduser("~/workspace/your_files/metalux_todos_2026-12-31/metalux_todos.py")
FILES = [
 "_0_00_-___GUIA_DE_CONSTRU__O_DO_SISTEMA_KOBLLUX_1_zrmc.md",
 "VERDADE___INTEGRAR_________ATIVAR__ATIVAR__ATIVAR___2_mlfp.md",
 "_0_00_-VERDADE___INTEGRAR_________MODO_ABSOR__O_DOS__LTIMOS_6_DOCUMENTOS_ATIVADO_3_lhqr.md",
 "VERDADE___INTEGRAR_________MODO_ABSOR__O_DOS_7_DOCUMENTOS_FINAIS_ATIVADO_5_mp46.md",
 "VERDADE___INTEGRAR_________MODO_ABSOR__O_DOS_4_DOCUMENTOS_FINAIS_ATIVADO_4_f25h.md",
 "VERDADE___INTEGRAR_________ANALISE_TOTAL_27_7_mpyk.md",
 "VERDADE___INTEGRAR_________MODO_LINGUAGEM_DE_M_QUINA_PULSO_ATIVADO_6_7mcm.md",
 "VERDADE___INTEGRAR___________S_MB_S_FIRMWARE___VERS_O_7.9___0x012123456789ABC___63_FACETAS___8_ksx2.md",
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
for i, name in enumerate(FILES, 1):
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
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=work, timeout=300)
        results[m] = {"exit": r.returncode, "stderr_tail": r.stderr[-200:]}
        for dp, _, fs in os.walk(work):
            for f in fs:
                if f.startswith(m + "_") and f.endswith("_report.json"):
                    prev[m] = os.path.join(dp, f)
    # leitura curta: titulo, headings, reguas Hz/opcode como escritas, comandos embutidos
    lines = text.splitlines()
    titulo = next((l.strip("# *") for l in lines if l.strip().startswith("#")), "")
    if not titulo:
        titulo = next((l.strip(" ║") for l in lines if "KODUX" in l), "")[:120]
    headings = [l.strip("# ").strip() for l in lines if re.match(r"^#{1,3} ", l)][:12]
    hz = Counter(re.findall(r"(\d+(?:[.,]\d+)?)\s*Hz", text))
    opcodes = sorted(set(re.findall(r"0x[0-9A-Fa-f]{2,}", text)))[:30]
    comandos = len(re.findall(r"(?i)\b(ativar|execute|executar|rode|rodar|comando)\b", text))
    tri = os.path.join(work, "state", "m4_sci_art.tri.txt")
    grade = open(tri, encoding="utf-8").read() if os.path.isfile(tri) else ""
    cards = sorted(os.listdir(os.path.join(work, "cards")))
    states = sorted(f for f in os.listdir(os.path.join(work, "state"))
                    if not f.startswith("espelho_"))
    entry = {"n": i, "arquivo": name, "titulo": titulo, "bytes": len(data),
             "linhas": len(lines), "sha256": sha,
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
    indice.append(entry); membros.append(membro)
    print(i, name[:50], len(data), entry["motores_exit"], cards)

conjunto = mt.make_chip("conjunto", "giro_9_arquivos_2026-12-31_conjunto",
                        membros, os.path.join(BASE, "chips"),
                        extra={"n_arquivos": len(membros),
                               "nota": "pedidos 09, chegaram 8; nono nao inventado"})
log = {"data": datetime.now(timezone.utc).astimezone().isoformat(),
       "pedidos": 9, "recebidos": len(FILES), "arquivos": indice,
       "chip_conjunto_sha256": conjunto["sha256_chip"],
       "arquivos_chip_conjunto": conjunto["arquivos_chip"]}
json.dump(log, open(os.path.join(BASE, "giro_log.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(indice, open(os.path.join(BASE, "INDICE.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("CONJUNTO", conjunto["sha256_chip"], "total bytes", sum(m["tamanho"] for m in membros))
