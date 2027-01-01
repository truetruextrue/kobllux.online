#!/usr/bin/env python3
"""Giro M1-M4 KOBLLUX VIVO 2026-12-31 22:43 -03. Nada publicado."""
import hashlib, importlib.util, json, os, re, shutil, subprocess, sys
BASE=os.path.expanduser("~/workspace/your_files/giro_kobllux_vivo_2026-12-31")
SCRIPTS=os.path.expanduser("~/workspace/your_files/conjectura_hannah_2026-12-30/scripts")
METALUX=os.path.expanduser("~/workspace/your_files/metalux_todos_2026-12-31/metalux_todos.py")
spec=importlib.util.spec_from_file_location("metalux_todos",METALUX)
mt=importlib.util.module_from_spec(spec); spec.loader.exec_module(mt)
orig=sorted(os.listdir(os.path.join(BASE,"originais")))
entradas=[(n,open(os.path.join(BASE,"originais",n),"rb").read()) for n in orig]
todo=b""
for i,(n,data) in enumerate(entradas,1):
    sha=hashlib.sha256(data).hexdigest()
    todo+=f"\n\n<!-- ∆{i:02d} {n} bytes={len(data)} sha256={sha} -->\n\n".encode()+data
os.makedirs(os.path.join(BASE,"todo_junto"),exist_ok=True)
open(os.path.join(BASE,"todo_junto","TODO_JUNTO_KOBLLUX_VIVO.md"),"wb").write(todo)

def giro(i,name,data,pacote_root):
    text=data.decode("utf-8","replace"); sha=hashlib.sha256(data).hexdigest()
    work=os.path.join(BASE,"rodagem",f"{i:02d}_{sha[:8]}")
    os.makedirs(os.path.join(work,"state"),exist_ok=True); os.makedirs(os.path.join(work,"cards"),exist_ok=True)
    direct=os.path.join(work,"state","espelho_input.txt"); mirror=os.path.join(work,"state","espelho_mirror.txt")
    open(direct,"w",encoding="utf-8").write(text)
    open(mirror,"w",encoding="utf-8").write("\n".join(l[::-1] for l in text.splitlines()))
    results={}; prev={}
    for m in ["m1","m2","m3","m4"]:
        cmd=[sys.executable,os.path.join(SCRIPTS,m+".py"),"--root",work,"--direct",direct,"--mirror",mirror]
        for k,v in prev.items(): cmd+=[f"--{k}",v]
        if m=="m4": cmd+=["--size","33","--base","3"]
        r=subprocess.run(cmd,capture_output=True,text=True,cwd=work,timeout=900)
        results[m]=r.returncode
        print(i,name,m,"exit",r.returncode,r.stdout.strip()[:120],r.stderr.strip()[:200],flush=True)
        for dp,_,fs in os.walk(work):
            for f in fs:
                if f.startswith(m+"_") and f.endswith("_report.json"): prev[m]=os.path.join(dp,f)
    cards=sorted(os.listdir(os.path.join(work,"cards")))
    states=sorted(f for f in os.listdir(os.path.join(work,"state")) if not f.startswith("espelho_"))
    tri=os.path.join(work,"state","m4_sci_art.tri.txt")
    grade=open(tri,encoding="utf-8").read() if os.path.isfile(tri) else ""
    tag=sha[:12]+"_"+re.sub(r"[^A-Za-z0-9_.-]+","_",name)[:60]
    membro={"nome":name,"sha256":sha,"tamanho":len(data),"deltas":[],"grade_tri":grade}
    chip=mt.make_chip("arquivo",tag,[membro],os.path.join(BASE,"chips"),
        extra={"arquivo":name,"bytes":len(data),"linhas":len(text.splitlines()),"motores":results})
    curto=re.sub(r"[^A-Za-z0-9]+","_",os.path.splitext(name)[0]).strip("_")[:56]
    pacote=os.path.join(pacote_root,f"{i:02d}_{curto}")
    for sub in ["cards","state","chip"]: os.makedirs(os.path.join(pacote,sub),exist_ok=True)
    open(os.path.join(pacote,name),"wb").write(data)
    for f in os.listdir(os.path.join(work,"cards")): shutil.copyfile(os.path.join(work,"cards",f),os.path.join(pacote,"cards",f))
    for f in os.listdir(os.path.join(work,"state")): shutil.copyfile(os.path.join(work,"state",f),os.path.join(pacote,"state",f))
    for f in chip["arquivos_chip"]:
        bf=os.path.basename(f); shutil.copyfile(os.path.join(BASE,"chips",bf),os.path.join(pacote,"chip",bf))
    # destaques
    def loadj(p):
        try: return json.load(open(p,encoding="utf-8"))
        except Exception: return {}
    m1=loadj(os.path.join(work,"state","m1_chars_report.json"))
    m2=loadj(os.path.join(work,"state","m2_lang_report.json"))
    m3=loadj(os.path.join(work,"state","m3_symbol_report.json"))
    m4=loadj(os.path.join(work,"state","m4_fractal_report.json"))
    ficha=(f"# Ficha {i:02d} — {name}\n\n- Bytes: {len(data):,} · Linhas: {len(text.splitlines()):,}\n"
           f"- SHA-256: `{sha}`\n- Motores: "+" · ".join(f"{k.upper()} exit {v}" for k,v in results.items())+
           f"\n- Cards: {', '.join(cards)}\n- Chip SHA-256: `{chip['sha256_chip']}`\n\n"
           "Giro M1–M4 2026-12-31 22:43 -03 (∆ ATIVAR ∞), append only, original intacto, nada publicado.\n")
    open(os.path.join(pacote,"FICHA.md"),"w",encoding="utf-8").write(ficha)
    return {"n":i,"arquivo":name,"bytes":len(data),"linhas":len(text.splitlines()),"sha256":sha,
            "motores_exit":results,"cards":cards,"states":states,"chip_sha256":chip["sha256_chip"],
            "pacote":os.path.relpath(pacote,BASE),
            "destaques":{"m1_direto":m1.get("direct"),"m2_direto":m2.get("direct"),
                         "m3_simbolos_direto":(m3.get("symbols") or {}).get("direct"),
                         "m3_padroes_direto":(m3.get("patterns") or {}).get("direct"),
                         "m4_invariantes":m4.get("invariants"),"m4_seed":m4.get("seed")}},membro

indice=[]; membros=[]
for i,(n,d) in enumerate(entradas,1):
    e,m=giro(i,n,d,os.path.join(BASE,"por_arquivo")); indice.append(e); membros.append(m)
e_todo,m_todo=giro(3,"TODO_JUNTO_KOBLLUX_VIVO.md",todo,os.path.join(BASE,"todo_junto_pacote"))
conjunto=mt.make_chip("conjunto","giro_kobllux_vivo_2026-12-31_conjunto",membros,os.path.join(BASE,"chips"),
    extra={"n_arquivos":len(membros),"nota":"KOBLLUX VIVO html + texto extraido 2026-12-31 22:43 -03"})
json.dump({"indice":indice,"todo":e_todo,"chip_conjunto":conjunto["sha256_chip"]},
          open(os.path.join(BASE,"INDICE.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
with open(os.path.join(BASE,"INDICE.md"),"w",encoding="utf-8") as fh:
    fh.write("# Índice — giro M1–M4 KOBLLUX VIVO (2026-12-31 22:43 -03)\n\n")
    for e in indice:
        fh.write(f"- {e['n']}. `{e['arquivo']}` — {e['bytes']} B, {e['linhas']} linhas, exit {e['motores_exit']}, chip `{e['chip_sha256'][:12]}…`, pacote `{e['pacote']}`\n")
    fh.write(f"- Todo junto: {e_todo['bytes']} B, exit {e_todo['motores_exit']}, chip `{e_todo['chip_sha256'][:12]}…`\n")
    fh.write(f"\nChip do conjunto: `{conjunto['sha256_chip']}`\n")
print("CONJUNTO",conjunto["sha256_chip"],"TODO",e_todo["bytes"],e_todo["motores_exit"],e_todo["chip_sha256"])
