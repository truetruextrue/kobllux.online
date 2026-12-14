#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KOBLLUX BOOTLOADER AST  ·  3-6-9-7  ·  VERDADE × INTEGRAR ÷ Δ = ∞
======================================================================
Uma ferramenta, quatro comandos (somente biblioteca padrão, Python 3.9+):

  scan     DIR            varre pasta real: hashes + AST (.py) + análise de .sh/.json/.cfg
                          + coligações (auto + curadas) -> grafo, árvore AST, READMEs
  listing  TREE_FILE      lê uma listagem `ls`/`tree` colada em .txt (ex.: TREE_CODEX.txt)
                          e produz a AST da árvore + classificação 3 camadas (heurística)
  verify   TREE_FILE DIR  confere se a listagem `tree` do apps bate com a pasta real
  hashes   DIR            só o manifesto de hashes

Camadas do pipeline interno (nomes do próprio projeto):
  0x03 DETECTAR  -> inventário + hashes
  0x06 INTEGRAR  -> AST + coligações
  0x09 EXPANDIR  -> árvore, mapa, READMEs
  0x07 SELAR     -> manifesto sha256 do que foi gerado

Segurança: valores de chaves/segredos NUNCA são lidos para a saída; só nomes de
variáveis e um aviso booleano. Amostras de texto de índices/sessões não são copiadas.
"""
import argparse, ast, builtins, collections, fnmatch, hashlib, json, os, re, sys, time

STDLIB = set(getattr(sys, "stdlib_module_names", ()))
BUILTINS = set(dir(builtins))
SECRET_RE = re.compile(r"(gsk_[A-Za-z0-9]{6,}|sk-[A-Za-z0-9_\-]{8,}|AIza[0-9A-Za-z_\-]{10,})")
PLACEHOLDERS = {"", "coloque_sua_chave_aqui", "SUA_CHAVE", "MINHA_KEY", "YOUR_API_KEY", "CHANGE_ME", "CHANGEME", "YOUR_KEY"}


# ───────────────────────────── utilidades ─────────────────────────────
def human(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024


def hashes(path):
    m, s = hashlib.md5(), hashlib.sha256()
    with open(path, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            m.update(ch); s.update(ch)
    return m.hexdigest(), s.hexdigest()


def read_text(path):
    return open(path, "r", encoding="utf-8", errors="replace").read()


def tolerant_json(path):
    raw = read_text(path).strip()
    if raw.endswith("\\n"):          # writer antigo do DELTA7 deixava '\n' literal no fim
        raw = raw[:-2].rstrip()
    return json.loads(raw)


def first_line(s, n=110):
    s = (s or "").strip().splitlines()
    return (s[0][:n] if s else "")


# ───────────────────────────── AST de Python ─────────────────────────────
def dotted(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr); node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return ".".join(reversed(parts))
    return None


def complexity(node):
    c = 1
    for n in ast.walk(node):
        if isinstance(n, (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.IfExp, ast.comprehension)):
            c += 1
        elif isinstance(n, ast.BoolOp):
            c += len(n.values) - 1
    return c


def func_info(fn, imported):
    calls, flags = [], set()
    for n in ast.walk(fn):
        if isinstance(n, ast.Call):
            d = dotted(n.func)
            if d:
                base = d.split(".")[0]
                if base in imported or (("." not in d) and d not in BUILTINS):
                    if d not in calls:
                        calls.append(d)
                last = d.split(".")[-1]
                if last in ("urlopen", "post", "get", "request") and base in ("urllib", "requests", "urlopen"):
                    flags.add("rede")
                if base == "subprocess":
                    flags.add("subprocess")
                if last in ("write_text", "write", "dump", "mkdir", "touch", "mv", "copy", "rename"):
                    flags.add("grava")
                if last in ("read_text", "read", "walk", "glob", "stat", "listdir", "load"):
                    flags.add("lê")
                if d == "open" or last == "open":
                    flags.add("lê/grava")
    args = [a.arg for a in fn.args.args]
    if fn.args.vararg: args.append("*" + fn.args.vararg.arg)
    if fn.args.kwarg: args.append("**" + fn.args.kwarg.arg)
    return {"name": fn.name, "line": fn.lineno, "end": getattr(fn, "end_lineno", fn.lineno), "args": args,
            "doc": first_line(ast.get_docstring(fn)), "cx": complexity(fn), "calls": calls[:10],
            "flags": sorted(flags)}


def py_summary(src, local_modules):
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        return {"parse_error": f"{e.msg} (L{e.lineno})"}
    imports = {"stdlib": [], "local": [], "third_party": []}
    imported = set()
    for n in ast.walk(tree):
        names = []
        if isinstance(n, ast.Import):
            names = [a.name for a in n.names]
            for a in n.names: imported.add((a.asname or a.name).split(".")[0])
        elif isinstance(n, ast.ImportFrom) and n.module and not n.level:
            names = [n.module]
            for a in n.names: imported.add(a.asname or a.name)
            imported.add(n.module.split(".")[0])
        for nm in names:
            top = nm.split(".")[0]
            bucket = "stdlib" if top in STDLIB else ("local" if top in local_modules else "third_party")
            if nm not in imports[bucket]:
                imports[bucket].append(nm)
    classes, funcs = [], []
    for n in tree.body:
        if isinstance(n, ast.ClassDef):
            classes.append({"name": n.name, "line": n.lineno,
                            "methods": [func_info(m, imported) for m in n.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))]})
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            funcs.append(func_info(n, imported))
    env, cli, events, urls, datas, procs = [], [], [], [], [], []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            d = dotted(n.func) or ""
            s0 = n.args[0].value if n.args and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str) else None
            if d in ("os.getenv", "os.environ.get", "environ.get") and s0 and s0 not in env: env.append(s0)
            if d.endswith("add_argument") and s0: cli.append(s0)
            if d.endswith("add_parser") and s0: cli.append("cmd:" + s0)
            if d in ("event",) and s0: events.append(s0)
            if d.startswith("subprocess.") and n.args and isinstance(n.args[0], (ast.List, ast.Tuple)):
                procs.append(" ".join(str(e.value) for e in n.args[0].elts[:4] if isinstance(e, ast.Constant)))
        elif isinstance(n, ast.Subscript):
            if dotted(n.value) in ("os.environ",) and isinstance(n.slice, ast.Constant) and n.slice.value not in env:
                env.append(n.slice.value)
        elif isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
            if isinstance(n.left, ast.Name) and n.left.id in ("DATA", "BASE") and isinstance(n.right, ast.Constant) and isinstance(n.right.value, str):
                p = f"{n.left.id.lower()}/{n.right.value}"
                if p not in datas: datas.append(p)
        elif isinstance(n, ast.Constant) and isinstance(n.value, str):
            v = n.value
            m = re.match(r"https?://[^\s'\"{}]+", v)
            if m and m.group(0) not in urls: urls.append(m.group(0))
    lines = src.count("\n") + 1
    return {"lines": lines, "nodes": sum(1 for _ in ast.walk(tree)), "cx": complexity(tree),
            "doc": first_line(ast.get_docstring(tree)), "imports": imports, "classes": classes, "functions": funcs,
            "env": env, "cli": cli, "events": events, "urls": urls[:6], "data_paths": datas, "subprocess": procs,
            "main_guard": "__name__" in src and "__main__" in src}


# ───────────────────────────── análise de Shell ─────────────────────────────
def sh_summary(src):
    lines = src.splitlines()
    out = {"lines": len(lines), "shebang": lines[0] if lines and lines[0].startswith("#!") else "",
           "set": [], "functions": [], "sources": [], "invokes": [], "exports": [], "modes": [], "sdcard_paths": []}
    for i, ln in enumerate(lines, 1):
        s = ln.strip()
        if s.startswith("set -"): out["set"].append(s)
        m = re.match(r"^([A-Za-z_][\w]*)\s*\(\)\s*\{?", s)
        if m and not s.startswith("#"): out["functions"].append({"name": m.group(1), "line": i})
        m = re.match(r"^(?:source|\.)\s+(\S+)", s)
        if m: out["sources"].append(m.group(1).strip('"'))
        for m in re.finditer(r"\b(python3?|bash|exec)\s+(?:\"?\$\{?\w+\}?[^\s\"]*\"?/)?\"?([\w./${}\-]+\.(?:py|sh))", s):
            out["invokes"].append({"by": m.group(1), "target": m.group(2), "line": i})
        for m in re.finditer(r"\bexport\s+([A-Za-z_]\w*)=", s):
            if m.group(1) not in out["exports"]: out["exports"].append(m.group(1))
        m = re.match(r"^([a-z_|*0-9]+(?:\|[a-z_*0-9]+)*)\)", s)
        if m and "case" not in s: out["modes"].append(m.group(1))
        for m in re.finditer(r"/sdcard/[\w./\-]+", s):
            if m.group(0) not in out["sdcard_paths"]: out["sdcard_paths"].append(m.group(0))
    return out


# ───────────────────────────── dados / config ─────────────────────────────
def shape(v, depth=0):
    if isinstance(v, dict):
        return {k: (shape(x, depth + 1) if depth < 1 else type(x).__name__) for k, x in list(v.items())[:24]}
    if isinstance(v, list):
        return f"list[{len(v)}]"
    return type(v).__name__


def data_summary(path, ext):
    try:
        if ext == ".jsonl":
            rows = [json.loads(l) for l in read_text(path).replace("\\n{", "\n{").splitlines() if l.strip().startswith("{")]
            keys = sorted({k for r in rows[:50] for k in r})
            st = collections.Counter(str(r.get("status")) for r in rows if "status" in r)
            stg = collections.Counter(str(r.get("stage")) for r in rows if "stage" in r)
            return {"records": len(rows), "keys": keys[:14], "status": dict(st), "stages": dict(stg)}
        if ext == ".json":
            o = tolerant_json(path)
            d = {"shape": shape(o)}
            if isinstance(o, dict):
                for k in ("scan_id", "batch_index", "total_count", "batch_size", "errors_count", "generated_at", "count", "status", "provider", "model", "engine"):
                    if k in o: d[k] = o[k]
                if isinstance(o.get("items"), list): d["items"] = len(o["items"])
                if isinstance(o.get("bucket_counts"), dict): d["bucket_counts"] = o["bucket_counts"]
                if isinstance(o.get("errors"), list): d["errors"] = [e.get("error") for e in o["errors"][:3]]
            return d
    except Exception as e:
        return {"unreadable_as_json": type(e).__name__}
    return {}


def secret_scan(path, text):
    """Retorna apenas NOMES e tipos — jamais valores."""
    found = []
    base = os.path.basename(path)
    for i, ln in enumerate(text.splitlines(), 1):
        m = re.match(r"^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)=(.*)$", ln) if not base.endswith(".py") else None
        if m:
            name, val = m.group(1), m.group(2).strip().strip("\"'")
            if re.search(r"KEY|TOKEN|SECRET|PASSWORD", name, re.I) and val.upper() not in {p.upper() for p in PLACEHOLDERS} and "$" not in val:
                found.append({"line": i, "name": name, "why": "valor não-vazio e não-placeholder"})
                continue
        if SECRET_RE.search(ln) and not re.match(r"^\s*#", ln) and not base.endswith(".pyc"):
            found.append({"line": i, "name": "(literal)", "why": "formato de chave de API (gsk_/sk-/AIza)"})
    return found


def kind_of(rel, name, ext):
    p = "/" + rel
    if ext == ".pyc": return "bytecode"
    if "/backups/" in p or ext == ".bak" or name.startswith("[backup]"): return "backup"
    if "/tests/" in p: return "test"
    if ext == ".py": return "python"
    if ext == ".sh": return "shell"
    if name in (".env", ".env.example") or ext in (".cfg", ".yaml", ".yml") or "/config/" in p or name in ("requirements.txt", "chain.sample.json"):
        return "config"
    if "/data/" in p or ext in (".jsonl", ".log"): return "data"
    if ext == ".md" or name == "LICENSE": return "doc"
    return "other"


# ───────────────────────────── scan ─────────────────────────────
def scan(root):
    root = os.path.abspath(root)
    inv, dirs = [], []
    for dp, dns, fns in os.walk(root):
        dns.sort(); fns.sort()
        rel_d = os.path.relpath(dp, root).replace(os.sep, "/")
        dirs.append("" if rel_d == "." else rel_d)
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            ext = os.path.splitext(fn)[1].lower()
            md5, sha = hashes(p)
            inv.append({"path": rel, "name": fn, "dir": "" if rel_d == "." else rel_d, "ext": ext, "bytes": os.path.getsize(p),
                        "md5": md5, "sha256": sha, "hidden": fn.startswith("."), "kind": kind_of(rel, fn, ext)})
    local_modules = {r["name"][:-3] for r in inv if r["ext"] == ".py"}
    py, sh, dat, sec = {}, {}, {}, {}
    for r in inv:
        p = os.path.join(root, r["path"])
        if r["ext"] == ".py":
            py[r["path"]] = py_summary(read_text(p), local_modules)
        elif r["ext"] == ".sh":
            sh[r["path"]] = sh_summary(read_text(p))
        elif r["ext"] in (".json", ".jsonl") and r["bytes"] < 12_000_000:
            dat[r["path"]] = data_summary(p, r["ext"])
        if r["ext"] in (".env", ".cfg", ".sh", ".py", ".md", ".txt", ".yaml", ".example") or r["name"].startswith(".env"):
            if r["bytes"] < 400_000:
                s = secret_scan(r["path"], read_text(p))
                if s: sec[r["path"]] = s
        if r["name"].startswith(".env") or r["ext"] == ".cfg":
            r["var_names"] = [m.group(1) for m in re.finditer(r"^\s*(?:export\s+)?([A-Za-z_]\w*)=", read_text(p), re.M)]
    return {"root": root, "files": inv, "dirs": sorted(set(dirs)), "py": py, "sh": sh, "data": dat, "secrets": sec}


# ───────────────────────────── coligações ─────────────────────────────
def build_edges(S, K):
    inv = S["files"]
    paths = {r["path"] for r in inv}
    dirset = set(S["dirs"])
    by_name = collections.defaultdict(list)
    for r in inv: by_name[r["name"]].append(r)

    def prefer(cands, src):
        cands = [c for c in cands if c["kind"] not in ("backup", "bytecode") and c["path"] != src] or []
        if not cands: return None
        def score(c):
            a, b = c["path"].split("/"), src.split("/")
            n = 0
            for x, y in zip(a, b):
                if x != y: break
                n += 1
            return (n, -len(a))
        return max(cands, key=score)

    edges = {}
    def add(src, dst, kind, note="", origin="auto"):
        k = (src, dst, kind)
        if k in edges:
            if note and note not in edges[k]["note"]: edges[k]["note"] = (edges[k]["note"] + " | " + note).strip(" |")
            if origin == "curated": edges[k]["origin"] = "curated"
        else:
            edges[k] = {"src": src, "dst": dst, "kind": kind, "note": note, "origin": origin}

    # 1) imports locais
    for f, info in S["py"].items():
        for mod in info.get("imports", {}).get("local", []):
            cand = [c for c in by_name.get(mod.split(".")[0] + ".py", [])]
            t = prefer(cand, f)
            if t: add(f, t["path"], "import", f"import {mod}")
    # 2) referências textuais a arquivos conhecidos
    GENERIC = {"README.md", "LICENSE", "index.json", "tags.json", "requirements.txt", "common.py"}
    targets = [r for r in inv if r["kind"] not in ("backup", "bytecode", "data") and len(r["name"]) >= 8 and r["name"] not in GENERIC and not r["hidden"]]
    for r in inv:
        if r["kind"] in ("backup", "bytecode", "data") or r["ext"] not in (".py", ".sh", ".md", ".yaml", ".cfg"): continue
        if "/data/" in "/" + r["path"]: continue
        txt = read_text(os.path.join(S["root"], r["path"]))
        for t in targets:
            if t["path"] == r["path"] or t["name"] not in txt: continue
            chosen = prefer(by_name[t["name"]], r["path"])
            if not chosen or chosen["path"] != t["path"]: continue
            kind = "documents" if r["ext"] == ".md" else None
            if not kind:
                runnable = t["ext"] in (".py", ".sh")
                for ln in txt.splitlines():
                    st = ln.strip()
                    if t["name"] not in ln or st.startswith("#") or st.startswith("echo"): continue
                    if r["ext"] == ".sh" and re.match(r"^(source|\.)\s", st) and t["ext"] in (".sh", ".cfg", ".env"): kind = "source"; break
                    if runnable and re.search(r"\b(python3?|bash|exec)\b", ln): kind = "exec"; break
                    if re.search(r"\b(install|cp|mv)\b", ln): kind = "installs"; break
                kind = kind or "refs"
            add(r["path"], t["path"], kind, "", "auto")
    # 3) bytecode -> fonte
    for r in inv:
        if r["ext"] == ".pyc":
            stem = r["name"].split(".")[0]
            src = os.path.dirname(os.path.dirname(r["path"])) + "/" + stem + ".py"
            if src in paths:
                m = open(os.path.join(S["root"], r["path"]), "rb").read(2)
                ver = {3571: "3.13", 3627: "3.14"}.get(int.from_bytes(m, "little"), "?")
                add(r["path"], src, "compiled_from", f"bytecode CPython {ver}")
    # 4) backups -> atual
    for r in inv:
        if r["kind"] == "backup" and "/backups/" in "/" + r["path"] and r["ext"] == ".py":
            cur = next((c for c in by_name[r["name"]] if c["kind"] not in ("backup", "bytecode")), None)
            if cur:
                add(r["path"], cur["path"], "backup_of", "idêntico ao atual" if cur["md5"] == r["md5"] else "versão ANTERIOR (difere do atual)")
    # 5) duplicatas por hash
    groups = collections.defaultdict(list)
    for r in inv:
        if r["bytes"] > 0: groups[r["md5"]].append(r["path"])
    dup = [sorted(v, key=lambda p: (p.count("/"), p)) for v in groups.values() if len(v) > 1]
    for g in dup:
        for other in g[1:]:
            add(other, g[0], "identical_to", f"md5 {inv[[x['path'] for x in inv].index(g[0])]['md5'][:8]}")
    # 6) curadas
    missing = []
    for src, dst, kind, note in K.get("edges", []):
        for p in (src, dst):
            if not p.startswith("ext:") and p not in paths and p not in dirset:
                missing.append(p)
        add(src, dst, kind, note, "curated")
    strong = {(k[0], k[1]) for k in edges if k[2] != "refs"}
    for k in [k for k in edges if k[2] == "refs" and (k[0], k[1]) in strong]:
        del edges[k]
    return sorted(edges.values(), key=lambda e: (e["src"], e["kind"], e["dst"])), dup, sorted(set(missing))


# ───────────────────────────── renderização da árvore ─────────────────────────────
ICON = {"python": "🐍", "shell": "🐚", "bytecode": "⚙️", "config": "🧩", "data": "🗃️", "doc": "📘", "test": "🧪", "backup": "🗄️", "other": "📄"}


def role_for(path, K):
    if path in K.get("files", {}): return K["files"][path]
    for pat, role in K.get("patterns", []):
        if fnmatch.fnmatch(path, pat): return role
    return ""


def dir_role(d, K):
    return K.get("dirs", {}).get(d, {}).get("role", "")


def data_brief(d):
    if not d: return ""
    bits = []
    for k in ("scan_id", "batch_index", "items", "total_count", "records", "status", "provider", "errors_count", "count"):
        if k in d and d[k] not in (None, {}, []):
            v = d[k]
            if k == "scan_id": v = str(v)[:8]
            bits.append(f"{k}={v}")
    return " ".join(bits)


def ast_children(f, S):
    info = S["py"].get(f)
    if not info: return []
    if "parse_error" in info: return [f"⚠ erro de parse: {info['parse_error']}"]
    out = [f"⟦AST⟧ {info['lines']} linhas · {info['nodes']} nós · complexidade {info['cx']}" + (f" · “{info['doc']}”" if info["doc"] else "")]
    imp = info["imports"]
    out.append("⤓ imports  stdlib[" + ", ".join(imp["stdlib"]) + "]" + (f"  local[{', '.join(imp['local'])}]" if imp["local"] else "") + (f"  3rd-party[{', '.join(imp['third_party'])}]" if imp["third_party"] else ""))
    def fl(fi, ind=""):
        fl_ = f" ⚑{','.join(fi['flags'])}" if fi["flags"] else ""
        cl = f"  ⇢ {', '.join(fi['calls'][:6])}" if fi["calls"] else ""
        return f"{ind}ƒ {fi['name']}({', '.join(fi['args'])}) L{fi['line']}–{fi['end']} cx={fi['cx']}{fl_}{cl}"
    for c in info["classes"]:
        out.append(f"◇ class {c['name']} L{c['line']}")
        for m in c["methods"]: out.append(fl(m, "   "))
    for fi in info["functions"]: out.append(fl(fi))
    if info["cli"]: out.append("⌨ CLI  " + " · ".join(info["cli"][:14]))
    if info["env"]: out.append("⚙ env  " + ", ".join(info["env"]))
    if info["events"]: out.append("✦ eventos  " + ", ".join(info["events"]))
    if info["data_paths"]: out.append("🗃 data  " + ", ".join(info["data_paths"]))
    if info["urls"]: out.append("🌐 rede  " + ", ".join(info["urls"]))
    if info["subprocess"]: out.append("▶ subprocess  " + " | ".join(info["subprocess"]))
    return out


def sh_children(f, S):
    s = S["sh"].get(f)
    if not s: return []
    out = [f"⟦SH⟧ {s['lines']} linhas · {s['shebang'] or 'sem shebang'}" + (f" · {s['set'][0]}" if s["set"] else "")]
    if s["functions"]: out.append("ƒ funções  " + ", ".join(f"{x['name']}@L{x['line']}" for x in s["functions"]))
    if s["modes"]: out.append("⌨ modos  " + " ".join(s["modes"]))
    if s["sources"]: out.append("⤓ source  " + ", ".join(s["sources"]))
    if s["invokes"]: out.append("▶ invoca  " + ", ".join(sorted({f"{x['by']}→{x['target']}" for x in s["invokes"]})))
    if s["exports"]: out.append("⚙ exporta  " + ", ".join(s["exports"]))
    return out


def edge_lines(f, E, S):
    outl, inn = [], []
    for e in E:
        if e["src"] == f and e["kind"] not in ("identical_to",):
            outl.append(e)
        if e["dst"] == f and e["kind"] not in ("identical_to",):
            inn.append(e)
    lines = []
    for e in outl[:10]:
        lines.append(f"⇢ {e['kind']} → {e['dst']}" + (f"  — {e['note']}" if e["note"] else ""))
    if len(outl) > 10: lines.append(f"⇢ … +{len(outl) - 10} saídas")
    srcs = sorted({f"{e['src']} ({e['kind']})" for e in inn})
    if srcs: lines.append("⇠ usado por  " + "; ".join(srcs[:6]) + (f"; … +{len(srcs) - 6}" if len(srcs) > 6 else ""))
    for e in E:
        if e["src"] == f and e["kind"] == "identical_to": lines.append(f"≡ idêntico a {e['dst']}")
    return lines


def render_tree(S, E, K, title):
    files_by_dir = collections.defaultdict(list)
    for r in S["files"]: files_by_dir[r["dir"]].append(r)
    subdirs = collections.defaultdict(list)
    for d in S["dirs"]:
        if d: subdirs[os.path.dirname(d)].append(d)
    L = []
    def emit(prefix, text, last):
        L.append(prefix + ("└─ " if last else "├─ ") + text)
    def rec_dir(d, prefix):
        entries = [("d", x) for x in subdirs.get(d, [])] + [("f", r) for r in files_by_dir.get(d, [])]
        entries.sort(key=lambda e: (os.path.basename(e[1]) if e[0] == "d" else e[1]["name"]).lower())
        for i, (t, x) in enumerate(entries):
            last = i == len(entries) - 1
            cont = prefix + ("   " if last else "│  ")
            if t == "d":
                n_files = sum(1 for r in S["files"] if r["dir"] == x or r["dir"].startswith(x + "/"))
                role = dir_role(x, K)
                emit(prefix, f"📁 **{os.path.basename(x)}/**  ·  {n_files} arq." + (f"  — {role}" if role else ""), last)
                rec_dir(x, cont)
            else:
                r = x
                role = role_for(r["path"], K)
                extra = data_brief(S["data"].get(r["path"]))
                sec = "  🔐 SEGREDO-LIKE (valor omitido)" if r["path"] in S["secrets"] else ""
                emit(prefix, f"{ICON.get(r['kind'], '📄')} `{r['name']}`  [{human(r['bytes'])} · md5:{r['md5'][:8]}]" + (f"  {extra}" if extra else "") + (f"  — {role}" if role else "") + sec, last)
                kids = ast_children(r["path"], S) + sh_children(r["path"], S)
                if r.get("var_names"): kids.append("⚙ variáveis (só nomes)  " + ", ".join(r["var_names"]))
                if r["kind"] not in ("data",):
                    kids += edge_lines(r["path"], E, S)
                elif r["path"] in {e["dst"] for e in E} or r["path"] in {e["src"] for e in E}:
                    kids += edge_lines(r["path"], E, S)
                for j, k in enumerate(kids):
                    L.append(cont + "   " + ("└ " if j == len(kids) - 1 else "├ ") + k)
    L.append(f"📦 **apps/**  ·  {len(S['files'])} arq. · {len(S['dirs'])} pastas (incl. raiz)" + (f"  — {dir_role('', K)}" if dir_role('', K) else ""))
    rec_dir("", "")
    return "\n".join(L)


# ───────────────────────────── READMEs por pasta ─────────────────────────────
def render_readme(d, S, E, K):
    files = [r for r in S["files"] if r["dir"] == d]
    subs = [x for x in S["dirs"] if x and os.path.dirname(x) == d]
    info = K.get("dirs", {}).get(d, {})
    name = "apps" if d == "" else "apps/" + d
    total = [r for r in S["files"] if r["dir"] == d or r["dir"].startswith(d + "/")] if d else S["files"]
    L = [f"# README_AST_ADENDO — `{name}/`", "",
         "> Adendo gerado pelo KOBLLUX Bootloader AST. **Não substitui** o `README.md` original da pasta (se existir); apenas documenta papel, AST e coligações.", "",
         f"**Papel:** {info.get('role') or '(sem descrição curada — ver tabela abaixo)'}", ""]
    if info.get("flow"): L += ["**Como opera:** " + info["flow"], ""]
    if info.get("run"):
        L += ["**Comandos:**", "```bash"] + info["run"] + ["```", ""]
    L += [f"**Escopo:** {len(files)} arquivo(s) direto(s) · {len(subs)} subpasta(s) · {len(total)} arquivo(s) em profundidade · {human(sum(r['bytes'] for r in total))}", ""]
    if subs:
        L += ["## Subpastas", "", "| pasta | arquivos (prof.) | papel |", "|---|---:|---|"]
        for x in subs:
            n = sum(1 for r in S["files"] if r["dir"] == x or r["dir"].startswith(x + "/"))
            L.append(f"| `{os.path.basename(x)}/` | {n} | {dir_role(x, K)} |")
        L.append("")
    if files:
        L += ["## Arquivos", "", "| arquivo | tipo | tamanho | md5 | papel / AST |", "|---|---|---:|---|---|"]
        for r in files:
            p = r["path"]
            extra = []
            if p in S["py"] and "parse_error" not in S["py"][p]:
                i = S["py"][p]
                cls = [c["name"] for c in i["classes"]]
                fns = [f["name"] for f in i["functions"]]
                extra.append(f"AST: {i['lines']} lin, cx={i['cx']}" + (f", classes: {', '.join(cls)}" if cls else "") + (f", funções: {', '.join(fns[:8])}{'…' if len(fns) > 8 else ''}" if fns else ""))
            if p in S["sh"]:
                s = S["sh"][p]
                extra.append("SH: " + (", ".join(f['name'] for f in s['functions']) or "script linear") + (f"; modos: {' '.join(s['modes'])}" if s["modes"] else ""))
            b = data_brief(S["data"].get(p))
            if b: extra.append(b)
            if p in S["secrets"]: extra.append("🔐 contém valor com cara de segredo (omitido)")
            role = role_for(p, K)
            L.append(f"| `{r['name']}` | {r['kind']} | {human(r['bytes'])} | `{r['md5'][:8]}` | " + " ".join(x for x in [role, "· ".join(extra)] if x).replace("|", "\\|") + " |")
        L.append("")
    paths_here = {r["path"] for r in files} | {d} if d else {r["path"] for r in files} | {""}
    outs = [e for e in E if (e["src"] in paths_here) and e["kind"] != "identical_to"]
    ins = [e for e in E if (e["dst"] in paths_here) and e["src"] not in paths_here and e["kind"] != "identical_to"]
    if outs:
        L += ["## Coligações de saída (esta pasta → outros)", "", "| origem | tipo | destino | nota |", "|---|---|---|---|"]
        for e in outs[:60]:
            L.append(f"| `{os.path.basename(e['src'])}` | {e['kind']} | `{e['dst']}` | {e['note'].replace('|', '/')} |")
        if len(outs) > 60: L.append(f"| … | | +{len(outs) - 60} coligações | ver `dados/apps_graph.json` |")
        L.append("")
    if ins:
        L += ["## Coligações de entrada (outros → esta pasta)", "", "| origem | tipo | destino aqui | nota |", "|---|---|---|---|"]
        for e in ins[:60]:
            L.append(f"| `{e['src']}` | {e['kind']} | `{os.path.basename(e['dst'].rstrip('/')) or e['dst']}` | {e['note'].replace('|', '/')} |")
        L.append("")
    dups = [g for g in S.get("_dup", []) if any(os.path.dirname(p) == d for p in g)]
    if dups:
        L += ["## Duplicatas por hash (md5)", ""]
        for g in dups: L.append("- " + " ≡ ".join(f"`{p}`" for p in g))
        L.append("")
    if info.get("notes"):
        L += ["## Observações", ""] + [f"- {n}" for n in info["notes"]] + [""]
    L += ["---", "`3×6×9×7 = 1134` · VERDADE × INTEGRAR ÷ Δ = ∞ · selo ✧⃝⚝ KOBLLUX Δ7"]
    return "\n".join(L) + "\n"


# ───────────────────────────── listagem (TREE_CODEX) ─────────────────────────────
FENCE = re.compile(r"^\s*```")
BRANCH = re.compile(r"^(?P<pre>(?:[│ ]\s{2}|\s{4})*)(?P<br>[├└]── )(?P<name>.+)$")


def decode_name(n):
    n = n.strip()
    if len(n) >= 2 and n[0] == n[-1] == "'":
        n = n[1:-1]
    return n.replace("'$'\\n''", "\n").replace("\\012", "\n")


def parse_tree_block(lines):
    """tree com ├── / └──  ->  lista de (depth, name)."""
    out = []
    for ln in lines:
        ln = ln.replace("\u00a0", " ")          # GNU tree imprime NBSP dentro do prefixo
        m = re.match(r"^\s?((?:│   |    )*)(?:├── |└── )(.+)$", ln.rstrip("\n"))
        if m:
            out.append((len(m.group(1)) // 4 + 1, decode_name(m.group(2))))
    return out


def tree_nodes(entries):
    """transforma (depth,name) em caminhos; dir = tem filhos."""
    stack, nodes = [], []
    for depth, name in entries:
        stack = stack[:depth - 1] + [name]
        nodes.append({"depth": depth, "name": name, "path": "/".join(stack)})
    for i, n in enumerate(nodes):
        n["children"] = i + 1 < len(nodes) and nodes[i + 1]["depth"] > n["depth"]
    return nodes


def code_blocks(text):
    blocks, cur, inside, head = [], [], False, None
    prev = ""
    for ln in text.splitlines():
        if FENCE.match(ln):
            if inside:
                blocks.append((head, cur)); cur = []
            else:
                head = prev
            inside = not inside
            continue
        if inside: cur.append(ln)
        elif ln.strip(): prev = ln.strip()
    return blocks


def listing(text, K):
    blocks = code_blocks(text)
    ls_top = None; tree_l2 = None; apps_tree = None
    for head, lines in blocks:
        joined = "\n".join(lines)
        if "tree -L2" in joined and tree_l2 is None: tree_l2 = lines
        elif "CODEX/apps $ tree" in joined and apps_tree is None: apps_tree = lines
        elif ".../JESUS_VERBO/CODEX $ ls" in joined and ls_top is None: ls_top = lines
    if tree_l2 is None: raise SystemExit("bloco `tree -L2` não encontrado")
    entries = parse_tree_block(tree_l2)
    nodes = tree_nodes(entries)
    rules = K.get("codex_layers", [])
    def layer_of(name):
        for layer, pats in rules:
            for p in pats:
                if fnmatch.fnmatch(name.lower(), p.lower()): return layer
        return "SEM_REGRA"
    top = [n for n in nodes if n["depth"] == 1]
    tree = []
    for n in top:
        kids = [m["name"] for m in nodes if m["depth"] == 2 and m["path"].startswith(n["path"] + "/")]
        is_dir = n["children"] or ("." not in n["name"])
        tree.append({"name": n["name"], "kind": "dir" if is_dir else "file", "layer": layer_of(n["name"]), "children_depth2": kids})
    return {"entries": len(entries), "top_level": len(top), "tree": tree, "nodes": nodes,
            "ls_top": [decode_name(l.strip()) for l in (ls_top or []) if l.strip() and "$" not in l],
            "apps_tree_block": apps_tree}


def verify_apps(listing_lines, S):
    """compara o bloco `tree` do apps com a pasta real (ignorando ocultos, como o `tree` faz)."""
    ent = parse_tree_block(listing_lines)
    nodes = tree_nodes(ent)
    tpaths = {"AI" if n["path"] == "AI" else n["path"] for n in nodes}
    real = {r["path"] for r in S["files"] if not any(part.startswith(".") for part in r["path"].split("/"))}
    real |= {d for d in S["dirs"] if d and not any(part.startswith(".") for part in d.split("/"))}
    hidden = sorted(r["path"] for r in S["files"] if any(part.startswith(".") for part in r["path"].split("/")))
    only_tree = sorted(tpaths - real); only_real = sorted(real - tpaths)
    return {"tree_entries": len(tpaths), "real_entries_visible": len(real), "hidden_files_not_in_tree": hidden,
            "only_in_listing": only_tree, "only_in_archive": only_real, "match": not only_tree and not only_real}


# ───────────────────────────── main ─────────────────────────────
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("scan"); a.add_argument("dir"); a.add_argument("--out", required=True); a.add_argument("--knowledge")
    a.add_argument("--write-readmes-into", help="grava README_AST_ADENDO.md dentro de cada pasta de DIR (modifica DIR)")
    b = sub.add_parser("listing"); b.add_argument("file"); b.add_argument("--out", required=True); b.add_argument("--knowledge")
    c = sub.add_parser("verify"); c.add_argument("file"); c.add_argument("dir")
    h = sub.add_parser("hashes"); h.add_argument("dir")
    args = ap.parse_args()
    K = json.load(open(args.knowledge, encoding="utf-8")) if getattr(args, "knowledge", None) else {}

    if args.cmd == "hashes":
        for r in scan(args.dir)["files"]: print(f"{r['sha256']}  {r['path']}")
        return
    if args.cmd == "verify":
        text = read_text(args.file)
        blk = next((l for h_, l in code_blocks(text) if "CODEX/apps $ tree" in "\n".join(l)), None)
        S = scan(args.dir)
        print(json.dumps(verify_apps(blk, S), ensure_ascii=False, indent=2)); return
    os.makedirs(args.out, exist_ok=True)
    if args.cmd == "listing":
        res = listing(read_text(args.file), K)
        json.dump(res, open(os.path.join(args.out, "CODEX_TREE_AST.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("top-level:", res["top_level"], "entradas:", res["entries"],
              "camadas:", dict(collections.Counter(t["layer"] for t in res["tree"]))); return
    # scan
    t0 = time.time()
    S = scan(args.dir)
    E, dup, missing = build_edges(S, K)
    S["_dup"] = dup
    graph = {"meta": {"generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "root": "apps", "files": len(S["files"]),
                      "dirs": len(S["dirs"]), "bytes": sum(r["bytes"] for r in S["files"]), "edges": len(E), "curated_edges_missing_endpoint": missing},
             "files": S["files"], "dirs": S["dirs"], "edges": E, "duplicate_groups": dup, "python_ast": S["py"], "shell": S["sh"],
             "data_summaries": S["data"], "secret_like": {p: [{"line": x["line"], "name": x["name"], "why": x["why"]} for x in v] for p, v in S["secrets"].items()}}
    json.dump(graph, open(os.path.join(args.out, "apps_graph.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(args.out, "MANIFESTO_HASHES_apps.tsv"), "w", encoding="utf-8") as f:
        f.write("path\tbytes\tmd5\tsha256\n")
        for r in S["files"]: f.write(f"{r['path']}\t{r['bytes']}\t{r['md5']}\t{r['sha256']}\n")
    with open(os.path.join(args.out, "apps.sha256"), "w", encoding="utf-8") as f:
        for r in S["files"]: f.write(f"{r['sha256']}  apps/{r['path']}\n")
    open(os.path.join(args.out, "_tree_body.md"), "w", encoding="utf-8").write(render_tree(S, E, K, "apps"))
    rd = os.path.join(args.out, "adendos_README", "apps")
    n = 0
    for d in S["dirs"]:
        tgt = os.path.join(rd, d) if d else rd
        os.makedirs(tgt, exist_ok=True)
        txt = render_readme(d, S, E, K)
        open(os.path.join(tgt, "README_AST_ADENDO.md"), "w", encoding="utf-8").write(txt); n += 1
        if args.write_readmes_into:
            open(os.path.join(args.write_readmes_into, d, "README_AST_ADENDO.md") if d else os.path.join(args.write_readmes_into, "README_AST_ADENDO.md"), "w", encoding="utf-8").write(txt)
    print(f"arquivos={len(S['files'])} pastas={len(S['dirs'])} arestas={len(E)} duplicatas={len(dup)} readmes={n} "
          f"py_ok={sum(1 for v in S['py'].values() if 'parse_error' not in v)}/{len(S['py'])} sem_endpoint={missing} t={time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
