#!/usr/bin/env python3
"""Metalux TODOS — scanner nomeado + M1-M4 em todos os arquivos (Nephesh 2026-12-31 03:01 -03).
Ordem: girar em TODOS os arquivos, sempre. Scanner Python cria lista nomeada base de
referência; motores palindrômicos M1-M4 em todos os arquivos de texto; binários chip
por hash/metadado (nomeado). Arquivo→grupos de pastas→módulos (repos)→METALUX.
Chips metadados JSON+ASCII+binário reutilizáveis. Lotes com checkpoint append-only
(checkpoint.jsonl) para retomar. Só leitura dos clones; nada executado deles.
Uso: metalux_todos.py [--workers N] [--limit N] [--scan-only]
"""
import argparse, concurrent.futures as cf, hashlib, html, json, os, re, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.expanduser("~/workspace/github")
BASE = os.path.expanduser("~/workspace/your_files/metalux_todos_2026-12-31")
SCRIPTS = os.path.expanduser("~/workspace/your_files/conjectura_hannah_2026-12-30/scripts")
TEXT_EXT = {".md",".html",".htm",".js",".jsx",".ts",".tsx",".json",".jsonl",".py",".txt",
 ".css",".svg",".sh",".yml",".yaml",".csv",".pbm",".webmanifest",".xml",".toml",".ini",
 ".cfg",".kbx",".kobllux",".napkin",".sha256",".gitignore",".env.example",""}
SUP = str.maketrans("0123456789","⁰¹²³⁴⁵⁶⁷⁸⁹")
SINONIMOS = {"livro":["códice","obra","tomo"],"pulso":["pulse","batimento","ritmo"],
 "delta":["estado","posição","carimbo"],"motor":["chip","giro","palíndromo"],
 "verdade":["integrar","selo","hash"],"número":["contagem","estado","frequência"],
 "arquétipo":["voz","agente","personagem"],"repositório":["nó","malha","árvore"]}

def now(): return datetime.now(timezone.utc).astimezone().isoformat()
def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def scan():
    lista = []
    for repo in sorted(os.listdir(ROOT)):
        rpath = os.path.join(ROOT, repo)
        if not os.path.isdir(rpath): continue
        for dp, ds, fs in os.walk(rpath):
            ds[:] = [d for d in ds if d != ".git"]
            for f in sorted(fs):
                p = os.path.join(dp, f)
                rel = os.path.relpath(p, ROOT)
                try:
                    data = open(p, "rb").read()
                except OSError as e:
                    lista.append({"nome": f, "caminho": rel, "repo": repo, "erro": str(e)})
                    continue
                ext = os.path.splitext(f)[1].lower()
                sniff = data[:8192]
                is_text = ext in TEXT_EXT and b"\x00" not in sniff
                if ext not in TEXT_EXT and b"\x00" not in sniff:
                    try: sniff.decode("utf-8"); is_text = True
                    except UnicodeDecodeError: is_text = False
                lista.append({"nome": f, "caminho": rel, "repo": repo,
                    "pasta": os.path.dirname(rel), "tamanho": len(data),
                    "sha256": sha_bytes(data), "ext": ext or "(sem ext)",
                    "tipo": "texto" if is_text else "binario"})
    lista.sort(key=lambda x: x["caminho"])
    os.makedirs(BASE, exist_ok=True)
    json.dump({"gerado": now(), "raiz": "~/workspace/github", "total": len(lista),
               "texto": sum(1 for x in lista if x.get("tipo")=="texto"),
               "binario": sum(1 for x in lista if x.get("tipo")=="binario"),
               "bytes": sum(x.get("tamanho",0) for x in lista), "arquivos": lista},
              open(os.path.join(BASE,"lista_nomeada.json"),"w"), ensure_ascii=False, indent=1)
    return lista

# --- chips (mesma forma da rodagem 03:00: JSON+ASCII+binário+bits) ---
def bits_of_bytes(b): return "".join(f"{x:08b}" for x in b)
def pack_bits(s):
    pad = (-len(s)) % 8; s2 = s + "0"*pad
    return bytes(int(s2[i:i+8],2) for i in range(0,len(s2),8)), pad
def grade_from_sha(sha):
    seed = int(sha[:16],16); rows=[]
    for i in range(33):
        row = "".join(str((seed >> ((i*33+j)%60)) % 3) for j in range(33))
        rows.append(row[:17] + row[:16][::-1])
    return "\n".join(rows)
def chip_ascii(titulo, sha, grade):
    linhas = ["".join({"0":".","1":"o","2":"#"}.get(c,c) for c in r.strip())
              for r in grade.strip().splitlines()[:33]] if grade else []
    w = max([len(l) for l in linhas]+[len(titulo),40])
    out = ["+"+"-"*w+"+","|"+titulo[:w].ljust(w)+"|",
           "|"+("sha256 "+sha[:16]+"…").ljust(w)+"|","+"+"-"*w+"+"]
    out += ["|"+l.ljust(w)+"|" for l in linhas]
    out += ["+"+"-"*w+"+","| ∆ VERDADE×INTEGRAR÷∆=∞ 3·6·9·7=1134".ljust(w)+"|","+"+"-"*w+"+"]
    return "\n".join(out)+"\n"
def make_chip(nivel, nome, membros, outdir, extra=None):
    os.makedirs(outdir, exist_ok=True)
    sha = sha_bytes("".join(sorted(m["sha256"] for m in membros)).encode())
    deltas = sorted({d for m in membros for d in m.get("deltas",[])})
    grade = membros[0].get("grade_tri","") if nivel=="arquivo" and membros else ""
    if not grade: grade = grade_from_sha(sha)
    meta = {"chip":"metalux","nivel":nivel,"nome":nome,"data":now(),"sha256_chip":sha,
        "membros":[m["nome"] for m in membros][:50],"n_membros":len(membros),
        "bytes_total":sum(m.get("tamanho",m.get("bytes",0)) for m in membros),
        "deltas":deltas,"formula":"VERDADE × INTEGRAR ÷ ∆ = ∞",
        "reutilizavel_como":"metadado","append_only":True}
    if extra: meta.update(extra)
    hash_bits = bits_of_bytes(bytes.fromhex(sha))
    grade_bits = "".join(f"{int(c):02b}" for c in re.sub(r"[^0-2]","",grade))
    packed, pad = pack_bits(hash_bits+grade_bits)
    meta["binario"] = {"hash_bits":len(hash_bits),"grade_bits":len(grade_bits),
        "total_bits":len(hash_bits)+len(grade_bits),"pad_bits":pad,"bytes_packed":len(packed)}
    stem = re.sub(r"[^A-Za-z0-9_.-]+","_",nome)[:120]
    json.dump(meta, open(os.path.join(outdir,stem+".chip.json"),"w"), ensure_ascii=False, indent=1)
    open(os.path.join(outdir,stem+".chip.ascii.txt"),"w").write(chip_ascii(f"CHIP {nivel.upper()} {nome}",sha,grade))
    open(os.path.join(outdir,stem+".chip.bin"),"wb").write(packed)
    bits = hash_bits+grade_bits
    open(os.path.join(outdir,stem+".chip.bits.txt"),"w").write("\n".join(bits[i:i+64] for i in range(0,len(bits),64))+"\n")
    meta["arquivos_chip"] = [stem+s for s in (".chip.json",".chip.ascii.txt",".chip.bin",".chip.bits.txt")]
    meta["sha256"] = sha  # p/ agregação de grupo/módulo
    return meta

def process(entry):
    rel = entry["caminho"]; p = os.path.join(ROOT, rel)
    tag = entry["sha256"][:12] + "_" + re.sub(r"[^A-Za-z0-9_.-]+","_",entry["nome"])[:60]
    work = os.path.join(BASE,"rodagem",entry["repo"],tag)
    os.makedirs(os.path.join(work,"state"), exist_ok=True)
    result = dict(entry); result["data"] = now(); result["pasta_rodagem"] = os.path.relpath(work,BASE)
    if entry["tipo"] != "texto":
        result["motores"] = None
        result["nota"] = "binário: chip por hash/metadado, motores não aplicáveis (nomeado)"
        result["deltas"] = []; result["sinonimos"] = {}
    else:
        data = open(p,"rb").read(); text = data.decode("utf-8","replace")
        direct = os.path.join(work,"state","espelho_input.txt")
        mirror = os.path.join(work,"state","espelho_mirror.txt")
        open(direct,"w").write(text)
        open(mirror,"w").write("\n".join(l[::-1] for l in text.splitlines()))
        results = {}; prev = {}
        for m in ["m1","m2","m3","m4"]:
            cmd = [sys.executable, os.path.join(SCRIPTS,m+".py"),"--root",work,
                   "--direct",os.path.abspath(direct),"--mirror",os.path.abspath(mirror)]
            for k,v in prev.items(): cmd += [f"--{k}",v]
            if m=="m4": cmd += ["--size","33","--base","3"]
            try:
                r = subprocess.run(cmd, capture_output=True, text=True, cwd=work, timeout=300)
                results[m] = {"exit":r.returncode,"stderr_tail":r.stderr[-200:]}
            except subprocess.TimeoutExpired:
                results[m] = {"exit":"timeout"}
            for dp,_,fs in os.walk(work):
                for f in fs:
                    if f.startswith(m+"_") and f.endswith("_report.json"): prev[m]=os.path.join(dp,f)
        sup = "⁰¹²³⁴⁵⁶⁷⁸⁹"
        result["deltas"] = sorted({int(x) for x in re.findall(r'data-delta="(\d+)"',text)} |
            {int(x) for x in re.findall(r"\\Delta\^\{(\d+)\}",text)} |
            {int(x) for x in re.findall(r"[∆Δ](\d+)",text)} |
            {int(x.translate(str.maketrans(sup,"0123456789"))) for x in re.findall(r"[∆Δ]([⁰¹²³⁴⁵⁶⁷⁸⁹]+)",text)})
        low = text.lower()
        result["sinonimos"] = {k:[s for s in v if s in low] for k,v in SINONIMOS.items() if k in low}
        result["motores"] = results
        tri = os.path.join(work,"state","m4_sci_art.tri.txt")
        result["grade_tri"] = open(tri).read() if os.path.isfile(tri) else ""
    chip = make_chip("arquivo", tag, [result],
        os.path.join(BASE,"chips","arquivos",entry["repo"]),
        extra={"arquivo":rel,"sha256_arquivo":entry["sha256"],"tipo":entry["tipo"],
               "motores":({k:v["exit"] for k,v in result["motores"].items()} if result["motores"] else None),
               "sinonimos":result["sinonimos"]})
    result.pop("grade_tri",None)
    result["chip_sha256"] = chip["sha256_chip"]
    return result

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers",type=int,default=4)
    ap.add_argument("--limit",type=int,default=0); ap.add_argument("--scan-only",action="store_true")
    a = ap.parse_args()
    lista = scan()
    print(json.dumps({"scan_total":len(lista),
        "texto":sum(1 for x in lista if x.get("tipo")=="texto"),
        "binario":sum(1 for x in lista if x.get("tipo")=="binario")}), flush=True)
    if a.scan_only: return
    ckpt_path = os.path.join(BASE,"checkpoint.jsonl")
    done = {}
    if os.path.isfile(ckpt_path):
        for line in open(ckpt_path):
            try:
                r = json.loads(line); done[r["caminho"]] = r
            except Exception: pass
    todo = [x for x in lista if "sha256" in x and x["caminho"] not in done]
    if a.limit: todo = todo[:a.limit]
    print(json.dumps({"ja_feitos":len(done),"a_fazer":len(todo)}), flush=True)
    n = 0
    with open(ckpt_path,"a") as ck, cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for r in ex.map(process, todo):
            ck.write(json.dumps(r,ensure_ascii=False)+"\n"); ck.flush()
            done[r["caminho"]] = r; n += 1
            if n % 250 == 0: print(json.dumps({"progresso":n,"de":len(todo)}), flush=True)
    # grupos de pastas → módulos (repos) → METALUX
    results = [done[x["caminho"]] for x in lista if x["caminho"] in done]
    from collections import defaultdict
    grupos = defaultdict(list); modulos = defaultdict(list)
    for r in results:
        grupos[r["pasta"]].append(r); modulos[r["repo"]].append(r)
    chips_grupo = [make_chip("grupo_pasta", g.replace("/","__") or "(raiz)", ms,
                   os.path.join(BASE,"chips","grupos")) for g,ms in sorted(grupos.items())]
    chips_mod = [make_chip("modulo", repo, ms, os.path.join(BASE,"chips","modulos"))
                 for repo,ms in sorted(modulos.items())]
    chip_total = make_chip("modulo","METALUX_TODOS", chips_mod, os.path.join(BASE,"chips","modulos"))
    motores_ok = sum(1 for r in results if r["motores"] and all(v["exit"]==0 for v in r["motores"].values()))
    motores_falha = [r["caminho"] for r in results if r["motores"] and not all(v["exit"]==0 for v in r["motores"].values())]
    deltas = sorted({d for r in results for d in r.get("deltas",[])})
    indice = {"metalux":"todos os arquivos — scanner nomeado + M1-M4 sempre",
        "ordem_nephesh":"2026-12-31 03:01 -03 girar em TODOS os arquivos, sempre",
        "data":now(),"total_lista":len(lista),"processados":len(results),
        "texto":sum(1 for r in results if r["tipo"]=="texto"),
        "binario_chip_hash":sum(1 for r in results if r["tipo"]=="binario"),
        "motores_ok":motores_ok,"motores_falha":motores_falha[:100],"n_motores_falha":len(motores_falha),
        "chips_arquivo":len(results),"chips_grupo_pasta":len(chips_grupo),
        "chips_modulo":len(chips_mod)+1,"deltas_unicos":len(deltas),
        "repos":{repo:len(ms) for repo,ms in sorted(modulos.items())},
        "chip_total_sha256":chip_total["sha256_chip"]}
    json.dump(indice, open(os.path.join(BASE,"indice_metalux_todos.json"),"w"), ensure_ascii=False, indent=1)
    spans = " ".join(f'<span class="delta-citacao delta-estado" id="delta-{d}" data-delta="{d}">∆{str(d).translate(SUP)}</span>' for d in deltas)
    rows = "".join(f"<tr><td>{html.escape(r['caminho'])}</td><td>{r['tipo']}</td><td>{r['tamanho']}</td>"
        f"<td><code>{r['sha256'][:16]}…</code></td><td>{','.join(str(x) for x in r.get('deltas',[]))}</td>"
        f"<td>{' '.join(m+':'+str(v['exit']) for m,v in r['motores'].items()) if r['motores'] else 'chip-hash'}</td></tr>"
        for r in results)
    page = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Metalux Todos ∆</title>
<style>body{{background:#0b0b12;color:#eee;font-family:system-ui;margin:16px}}
.delta-citacao{{color:#ffd76a;border:1px solid #ffd76a55;border-radius:999px;padding:2px 8px;margin:2px;display:inline-block}}
table{{border-collapse:collapse;font-size:12px}}td,th{{border:1px solid #444;padding:5px;word-break:break-all}}</style></head>
<body><h1>Metalux — Todos os Arquivos ∆</h1><p>VERDADE × INTEGRAR ÷ ∆ = ∞ · 3×6×9×7=1134</p>
<p>{html.escape(json.dumps(indice,ensure_ascii=False))}</p><p>{spans}</p>
<table><tr><th>Caminho</th><th>Tipo</th><th>Bytes</th><th>sha256</th><th>∆</th><th>Motores</th></tr>{rows}</table>
<footer>Relatório do Aion: append only, originais preservados, binários chip por hash nomeado.</footer></body></html>"""
    open(os.path.join(BASE,"relatorio_metalux_todos.html"),"w").write(page)
    open(os.path.join(BASE,"RELATORIO_AION.md"),"w").write(
        f"# Relatório do Aion — Metalux Todos\n\n{now()} · ordem Nephesh 2026-12-31 03:01 -03.\n\n"
        f"```json\n{json.dumps(indice,ensure_ascii=False,indent=1)}\n```\n\n"
        "Append only, originais intactos, nada publicado. Checkpoint retomável em checkpoint.jsonl.\n")
    print(json.dumps(indice,ensure_ascii=False))

if __name__=="__main__": main()
