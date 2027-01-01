#!/usr/bin/env python3
"""Camada append: giro do TODO concatenado + aprendizado Markdown Python vivo.
Ordem Nephesh 2026-12-31 21:00 -03. Nao altera existente."""
import hashlib, importlib.util, json, os, re, shutil, subprocess, sys

BASE = os.path.expanduser("~/workspace/your_files/giro_zip_veeb_2026-12-31")
SCRIPTS = os.path.expanduser("~/workspace/your_files/conjectura_hannah_2026-12-30/scripts")
METALUX = os.path.expanduser("~/workspace/your_files/metalux_todos_2026-12-31/metalux_todos.py")
spec = importlib.util.spec_from_file_location("metalux_todos", METALUX)
mt = importlib.util.module_from_spec(spec); spec.loader.exec_module(mt)

indice = json.load(open(os.path.join(BASE, "INDICE.json"), encoding="utf-8"))
assert len(indice) == 126

# ---- documento unico concatenado na ordem do indice ----
todo_dir = os.path.join(BASE, "todo_junto")
os.makedirs(os.path.join(todo_dir, "cards"), exist_ok=True)
os.makedirs(os.path.join(todo_dir, "state"), exist_ok=True)
os.makedirs(os.path.join(todo_dir, "chip"), exist_ok=True)
partes, membros = [], []
for e in indice:
    pacote = os.path.join(BASE, e["pacote"])
    # original dentro do pacote: arquivo que nao e FICHA.md
    orig = [f for f in os.listdir(pacote) if f != "FICHA.md" and os.path.isfile(os.path.join(pacote, f))]
    assert len(orig) == 1, (e["n"], orig)
    data = open(os.path.join(pacote, orig[0]), "rb").read()
    assert hashlib.sha256(data).hexdigest() == e["sha256"], e["n"]
    text = data.decode("utf-8", "replace")
    partes.append(f"\n\n<!-- ∆{e['n']:03d} · {e['arquivo']} · origem {e['origem']} · "
                  f"{e['bytes']} B · sha256 {e['sha256']} -->\n\n" + text)
    membros.append({"nome": e["arquivo"], "sha256": e["sha256"],
                    "tamanho": e["bytes"], "deltas": e.get("deltas", []), "grade_tri": ""})
cab = ("# TODO JUNTO — zip V.E.E.B + txt, 126 arquivos concatenados na ordem do indice\n\n"
       "Ordem de Nephesh 2026-12-31 21:00 -03: M1-M4 em todos individuais e em todos juntos. "
       "Cada parte abre com marcador delta numerado, nome, origem, bytes e sha256 do original.\n")
todo_text = cab + "".join(partes)
todo_path = os.path.join(todo_dir, "TODO_JUNTO_126.md")
open(todo_path, "w", encoding="utf-8").write(todo_text)
todo_sha = hashlib.sha256(todo_text.encode("utf-8")).hexdigest()

# ---- giro M1-M4 no todo ----
direct = os.path.join(todo_dir, "state", "espelho_input.txt")
mirror = os.path.join(todo_dir, "state", "espelho_mirror.txt")
open(direct, "w", encoding="utf-8").write(todo_text)
open(mirror, "w", encoding="utf-8").write("\n".join(l[::-1] for l in todo_text.splitlines()))
results, prev = {}, {}
for m in ["m1", "m2", "m3", "m4"]:
    cmd = [sys.executable, os.path.join(SCRIPTS, m + ".py"), "--root", todo_dir,
           "--direct", direct, "--mirror", mirror]
    for k, v in prev.items():
        cmd += [f"--{k}", v]
    if m == "m4":
        cmd += ["--size", "33", "--base", "3"]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=todo_dir, timeout=900)
    results[m] = r.returncode
    print(m, r.returncode, r.stderr[-300:] if r.returncode else "", flush=True)
    for dp, _, fs in os.walk(todo_dir):
        for f in fs:
            if f.startswith(m + "_") and f.endswith("_report.json"):
                prev[m] = os.path.join(dp, f)
tri = os.path.join(todo_dir, "state", "m4_sci_art.tri.txt")
grade = open(tri, encoding="utf-8").read() if os.path.isfile(tri) else ""
chip = mt.make_chip("conjunto", "todo_junto_126", membros + [
    {"nome": "TODO_JUNTO_126.md", "sha256": todo_sha,
     "tamanho": len(todo_text.encode("utf-8")), "deltas": list(range(1, 127)),
     "grade_tri": grade}],
    os.path.join(todo_dir, "chip"),
    extra={"n_arquivos": 126, "todo_bytes": len(todo_text.encode("utf-8")),
           "todo_linhas": len(todo_text.splitlines()), "todo_sha256": todo_sha,
           "motores_todo": results})
ficha = (f"# Ficha — TODO JUNTO (126 arquivos concatenados)\n\n"
         f"- Bytes: {len(todo_text.encode('utf-8')):,} · Linhas: {len(todo_text.splitlines()):,}\n"
         f"- SHA-256: `{todo_sha}`\n"
         f"- Motores no todo: " + " · ".join(f"{k.upper()} exit {v}" for k, v in results.items()) + "\n"
         f"- Cards: {', '.join(sorted(os.listdir(os.path.join(todo_dir,'cards'))))}\n"
         f"- Chip do todo SHA-256: `{chip['sha256_chip']}`\n\n"
         "Camada append de 2026-12-31 21:00 -03, ordem de Nephesh. "
         "Individuais ja girados 504/504; aqui o giro do conjunto como documento unico.\n")
open(os.path.join(todo_dir, "FICHA.md"), "w", encoding="utf-8").write(ficha)
print(json.dumps({"todo_bytes": len(todo_text.encode()), "todo_linhas": len(todo_text.splitlines()),
                  "todo_sha256": todo_sha, "motores": results,
                  "chip_todo": chip["sha256_chip"]}, ensure_ascii=False))
