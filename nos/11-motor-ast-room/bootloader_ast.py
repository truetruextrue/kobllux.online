#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KOBLLUX_Δ³ · BOOTLOADER AST  (somente leitura · stdlib · Python >= 3.9)

Não importa nem executa código do projeto. Faz: hashing, parse AST (ast.parse), `bash -n`,
verificação de assinatura estrutural e imprime o plano  0x03 DETECTAR → 0x06 INTEGRAR → 0x09 EXPANDIR → 0x07 SELAR.

  python3 bootloader_ast.py verify <apps_dir>                 # SHA-256 + deriva estrutural (usa manifesto_hashes.json)
  python3 bootloader_ast.py boot   <apps_dir> [--instancia delta7|legado|gemini]
  python3 bootloader_ast.py ast    <apps_dir>                 # árvore AST em JSON (stdout)
  python3 bootloader_ast.py codex  <codex_dir>                # confere TREE_CODEX (usa codex_manifest.json)

Segredos: nunca lê valores de .env/.cfg; só informa se variáveis de ambiente estão definidas (sim/não).
"""
import ast, hashlib, importlib.util, json, os, pathlib, shutil, stat, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SEAL = "KOBLLUX_Δ³::3697::Δ÷0::✧⃝⚝"
OPCODES = [("0x03", "DETECTAR", "UNO"), ("0x06", "INTEGRAR", "DUO"), ("0x09", "EXPANDIR", "TRINITY"), ("0x07", "SELAR", "HORUS")]
D7 = "AI/ChatGPT/KOBLLUX_DELTA7"
OK, BAD, WARN = "✓", "✗", "!"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def struct_sig(src):
    """Mesma assinatura do manifesto: estável entre versões de Python (não usa ast.dump)."""
    t = ast.parse(src)
    mods, consts, sig = set(), set(), []
    for n in ast.walk(t):
        if isinstance(n, ast.Import):
            mods.update(a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.ImportFrom) and n.module:
            mods.add(n.module.split(".")[0])
    for n in t.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            sig.append("fn:%s(%s)" % (n.name, ",".join(a.arg for a in n.args.args)))
        elif isinstance(n, ast.ClassDef):
            sig.append("cls:%s" % n.name)
        elif isinstance(n, (ast.Assign, ast.AnnAssign)):
            for x in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                if isinstance(x, ast.Name) and (x.id.isupper() or (x.id.startswith("_") and x.id[1:].isupper())):
                    consts.add(x.id)
    sig += ["imp:" + m for m in mods] + ["const:" + c for c in consts]
    return hashlib.sha256("\n".join(sorted(sig)).encode()).hexdigest()


def load(name):
    p = HERE / name
    if not p.is_file():
        sys.exit("faltando %s ao lado do bootloader" % name)
    return json.load(open(p, encoding="utf-8"))


def line(mark, msg):
    print(" %s %s" % (mark, msg))


# ------------------------------------------------------------------ verify
def cmd_verify(root):
    man = load("manifesto_hashes.json")["files"]
    ok = bad = drift = 0
    present = set()
    for rel in sorted(man):
        p = root / rel
        if not p.is_file():
            line(BAD, "ausente: " + rel); bad += 1; continue
        present.add(rel)
        m = man[rel]
        if p.stat().st_size == m["size"] and sha256(p) == m["sha256"]:
            ok += 1
        else:
            bad += 1; line(BAD, "hash/tamanho difere: " + rel)
            if "struct_sig" in m and rel.endswith((".py", ".bak")):
                try:
                    same = struct_sig(p.read_text(encoding="utf-8")) == m["struct_sig"]
                    line(WARN, "   estrutura AST %s" % ("IGUAL (mudança só em corpo/comentário)" if same else "DERIVOU (assinaturas fn/cls/imports/consts mudaram)"))
                    drift += 0 if same else 1
                except SyntaxError as e:
                    line(BAD, "   erro de sintaxe: %s" % e)
    extra = sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and str(p.relative_to(root)) not in man)
    for x in extra[:40]:
        line(WARN, "novo (não está no manifesto — esperado p/ data/ append-only): " + x)
    print("\nverify: %d ok · %d divergentes · %d com deriva estrutural · %d novos · %d no manifesto" % (ok, bad, drift, len(extra), len(man)))
    return 0 if bad == 0 else 1


# ------------------------------------------------------------------ boot
def check_code(root):
    bad = 0
    for p in sorted(root.rglob("*")):
        if p.suffix == ".py" and p.is_file():
            try:
                ast.parse(p.read_text(encoding="utf-8"))
            except SyntaxError as e:
                line(BAD, "AST %s: %s" % (p.relative_to(root), e)); bad += 1
        elif p.suffix == ".sh" and p.is_file() and shutil.which("bash"):
            if subprocess.run(["bash", "-n", str(p)], capture_output=True).returncode:
                line(BAD, "bash -n %s" % p.relative_to(root)); bad += 1
    line(OK if not bad else BAD, "sintaxe: .py via ast.parse e .sh via bash -n (nenhum código executado)")
    return bad


def scan_groups(idx_dir):
    g = {}
    for p in idx_dir.glob("index_*.json"):
        try:
            raw = p.read_text(encoding="utf-8").strip()
            raw = raw[:-2].rstrip() if raw.endswith("\\n") else raw
            o = json.loads(raw)
            g.setdefault(o["scan_id"], []).append((o["batch_index"], o["total_count"], o["batch_size"]))
        except Exception:
            continue
    out = []
    for sid, rec in g.items():
        tot, bs = rec[0][1], rec[0][2]
        exp = -(-tot // bs) if bs else None
        out.append((sid, len(rec), exp, sorted(r[0] for r in rec) == list(range(exp or 0)), tot))
    return out


def cmd_boot(root, inst):
    print("KOBLLUX_Δ³ · BOOT · instância=%s · raiz=%s\n" % (inst, root))
    fails = 0
    print("0x00 PREFLIGHT")
    line(OK if sys.version_info >= (3, 9) else BAD, "Python %s (DELTA7 pede ≥ 3.9)" % sys.version.split()[0])
    line(OK if shutil.which("bash") else BAD, "bash disponível")
    line(OK if shutil.which("gh") else WARN, "gh CLI %s (opcional: /github no chat)" % ("presente" if shutil.which("gh") else "ausente"))
    fails += check_code(root)
    if inst == "delta7":
        core = root / D7 / "core"
        miss = [m for m in ("common", "scanner", "integrator", "observer", "memory_context", "model_gateway", "tool_router", "engine") if not (core / (m + ".py")).is_file()]
        line(OK if not miss else BAD, "core/: 8 módulos %s" % ("presentes" if not miss else "faltando " + ",".join(miss)))
        fails += bool(miss)
        env = pathlib.Path(os.environ.get("KOBLLUX_AI_ENV", "~/.config/kobllux/ai.env")).expanduser()
        if env.is_file():
            insecure = stat.S_IMODE(env.stat().st_mode) & 0o077
            line(BAD if insecure else OK, "ai.env %s (exige chmod 600 — model_gateway aborta o import se inseguro)" % ("INSEGURO" if insecure else "com permissão 600"))
            fails += bool(insecure)
        else:
            line(WARN, "ai.env ausente (ok se as variáveis vierem do ambiente)")
        prov = os.environ.get("OPENAI_PROVIDER", "groq").lower()
        names = ("GEMINI_API_KEY",) if prov == "gemini" else ("OPENAI_API_KEY",)
        for n in names:
            line(OK if os.environ.get(n) else WARN, "%s %s no ambiente (valor nunca exibido)" % (n, "definida" if os.environ.get(n) else "AUSENTE → engine cairá em LOCAL_FALLBACK"))
        roots = [x.strip() for x in os.environ.get("SCAN_ROOTS", "/sdcard/JESUS_VERBO/CODEX;/sdcard/Notas;/sdcard/Download;/sdcard/Documents").split(";") if x.strip()]
        groups = scan_groups(root / D7 / "data" / "indexes")
        print()
        for code, name, cyc in OPCODES:
            print("%s %s  (%s)" % (code, name, cyc))
            if code == "0x03":
                for r in roots:
                    line(OK if os.path.isdir(os.path.expanduser(r)) else WARN, "raiz de varredura %s" % r)
                print("     ▶ bash activate_delta7.sh uno --roots \"%s\"" % ";".join(roots))
            elif code == "0x06":
                if groups:
                    for sid, n, exp, full, tot in sorted(groups, key=lambda g: -g[4]):
                        line(OK if full else WARN, "scan %s: %d/%s lotes · %d itens · %s" % (sid[:8], n, exp, tot, "COMPLETO" if full else "INCOMPLETO"))
                else:
                    line(WARN, "nenhum índice válido — rode 0x03 antes")
                print("     ▶ bash activate_delta7.sh duo")
            elif code == "0x09":
                print("     ▶ bash activate_delta7.sh trinity [--prompt \"...\"]      (ou: cli)")
            else:
                print("     ▶ (cd %s/core && python observer.py)      # engine só registra o evento CYCLE_RECORDED" % D7)
                print("     ▶ bash activate_delta7.sh memory-status")
            print()
        print("     ciclo completo: bash activate_delta7.sh correlacionar --roots \"...\"  (03→06→09; o observer é à parte)")
    elif inst == "legado":
        a = root / "AI/ChatGPT/activate_chatgpt.sh"
        line(OK if a.is_file() else BAD, "activate_chatgpt.sh"); fails += not a.is_file()
        for code, name, cyc in OPCODES[:3]:
            print("\n%s %s (%s)\n     ▶ bash AI/ChatGPT/activate_chatgpt.sh %s" % (code, name, cyc, cyc.lower()))
        print("\n     ou: bash AI/ChatGPT/activate_chatgpt.sh correlacionar   |   panel   |   cli")
    else:
        gdir = root / "AI/Gemini"
        for f in ("kobllux_gemini.py", "kobllux_gemini.sh", "kobllux_corr_panel.sh"):
            line(OK if (gdir / f).is_file() else BAD, f); fails += not (gdir / f).is_file()
        line(OK if (gdir / ".env").is_file() else WARN, ".env %s (conteúdo não lido)" % ("presente" if (gdir / ".env").is_file() else "ausente"))
        for mod in ("typer", "rich"):
            if importlib.util.find_spec(mod):
                line(OK, "módulo %s presente" % mod)
            else:
                line(WARN, "módulo %s não encontrado (pip install -r requirements.txt)" % mod)
        print("\n     ▶ ./kobllux_gemini.sh \"pergunta\"      ▶ python kobllux_gemini.py correlate RAIZ --out correlacao_gemini.json")
        line(WARN, "kobllux_corr_panel.sh usa `--root=`, mas `root` é argumento posicional no Typer — prefira a forma posicional acima")
    sel = {"@context": "kobllux", "@type": "DeltaState", "cycle": ["0x03_DETECTAR", "0x06_INTEGRAR", "0x09_EXPANDIR", "0x07_SELAR"],
           "equation": "VERDADE×INTEGRAR÷Δ=∞", "seed": "3×6×9×7=1134", "instancia": inst, "falhas": fails, "checksum": SEAL}
    print("\n" + json.dumps(sel, ensure_ascii=False, indent=2))
    return 0 if not fails else 1


# ------------------------------------------------------------------ ast
def cmd_ast(root):
    out = {}
    for p in sorted(root.rglob("*.py")):
        src = p.read_text(encoding="utf-8")
        try:
            t = ast.parse(src)
        except SyntaxError as e:
            out[str(p.relative_to(root))] = {"erro": str(e)}; continue
        out[str(p.relative_to(root))] = {
            "nodes": sum(1 for _ in ast.walk(t)),
            "funcs": [{"name": n.name, "line": n.lineno, "args": [a.arg for a in n.args.args]} for n in t.body if isinstance(n, ast.FunctionDef)],
            "classes": [n.name for n in t.body if isinstance(n, ast.ClassDef)],
            "struct_sig": struct_sig(src)}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


# ------------------------------------------------------------------ codex
def cmd_codex(root):
    man = load("codex_manifest.json")["top_level"]
    have = {p.name: p for p in root.iterdir()}
    low = {k.casefold(): k for k in have}
    miss = ext = 0
    for x in man:
        n = x["name"].replace("\\012", "\n")
        if n in have:
            ok = (have[n].is_dir()) == (x["type"] == "dir")
            line(OK if ok else WARN, "%-48s %-8s %s" % (n[:48].replace("\n", "⏎"), x["layer"], "" if ok else "tipo difere (esperado %s)" % x["type"]))
        elif n.casefold() in low:
            line(WARN, "%s existe com outra caixa: %s" % (n, low[n.casefold()]))
        else:
            line(BAD, "%-48s %-8s AUSENTE" % (n[:48].replace("\n", "⏎"), x["layer"])); miss += 1
    names = {x["name"].replace("\\012", "\n") for x in man}
    for k in sorted(set(have) - names):
        line(WARN, "fora do TREE_CODEX: " + k); ext += 1
    print("\ncodex: %d esperadas · %d ausentes · %d extras" % (len(man), miss, ext))
    return 0 if not miss else 1


def main(argv):
    if len(argv) < 3 or argv[1] not in ("verify", "boot", "ast", "codex"):
        print(__doc__); return 2
    root = pathlib.Path(argv[2]).resolve()
    if not root.is_dir():
        sys.exit("pasta inexistente: %s" % root)
    inst = argv[argv.index("--instancia") + 1] if "--instancia" in argv else "delta7"
    return {"verify": lambda: cmd_verify(root), "boot": lambda: cmd_boot(root, inst), "ast": lambda: cmd_ast(root), "codex": lambda: cmd_codex(root)}[argv[1]]()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
