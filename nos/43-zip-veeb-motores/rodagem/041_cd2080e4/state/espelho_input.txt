
# -*- coding: utf-8 -*-
"""
kobllux_tetra_story.py — Narrativa + Fractal + Auditoria + Tema KOBLLUX
Inclui: narrativa em cores, geração Sierpinski (OBJ), JSON para CI,
hashes MD5/SHA256, verificações (hash único e em lote), strict mode,
tamanhos/tempos e agora: --theme/--theme-force/--auto-theme.
"""

import argparse, json, math, sys, time, hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple, Dict, Set, Optional

from kobllux_theme import ansi_palette, detect_theme, theme_block

# ========== Globals / ANSI (definido após parse com tema) ==========
C = ansi_palette("neutro", no_color=False)  # temporário; será reconfigurado
NO_COLOR = False

def narrar(titulo: str, texto: str) -> None:
    barra = "─"*76
    print("\n"+barra)
    print(C["c_title"]("✦ "+titulo))
    print(barra)
    print(texto.rstrip()+"\n")

# =========================
# Geometria / Fractal
# =========================
Vec3 = Tuple[float, float, float]

def tetra_base() -> List[Vec3]:
    s = (2.0**0.5)/2.0
    return [( s,0,-1/3),( -s,0,-1/3),(0, s,2/3),(0,-s,2/3)]

@dataclass(frozen=True)
class Tetra:
    v0: Vec3; v1: Vec3; v2: Vec3; v3: Vec3
    def vertices(self): return [self.v0,self.v1,self.v2,self.v3]
    def sub_tetras(self) -> List['Tetra']:
        v = self.vertices()
        mid = lambda a,b: ((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2)
        m01,m02,m03 = mid(v[0],v[1]), mid(v[0],v[2]), mid(v[0],v[3])
        m12,m13,m23 = mid(v[1],v[2]), mid(v[1],v[3]), mid(v[2],v[3])
        return [Tetra(v[0],m01,m02,m03), Tetra(m01,v[1],m12,m13),
                Tetra(m02,m12,v[2],m23), Tetra(m03,m13,m23,v[3])]

def gerar_sierpinski_nivel(nivel: int) -> List[Tetra]:
    v = tetra_base(); tetras=[Tetra(*v)]
    for _ in range(nivel):
        prox=[]; [prox.extend(t.sub_tetras()) for t in tetras]; tetras=prox
    return tetras

def _mesh_unificada(tetras: List[Tetra]):
    vert_map: Dict[Vec3,int]={}; verts: List[Vec3]=[]; faces:Set[Tuple[int,int,int]]=set()
    def add(v:Vec3)->int:
        if v in vert_map: return vert_map[v]
        vid=len(verts)+1; vert_map[v]=vid; verts.append(v); return vid
    F=[(0,1,2),(0,3,1),(1,3,2),(0,2,3)]
    for t in tetras:
        idx=[add(vx) for vx in t.vertices()]
        for i,j,k in F: faces.add(tuple(sorted((idx[i],idx[j],idx[k]))))
    return verts, sorted(list(faces))

def export_obj_por_tetra(tetras: List[Tetra], path: str) -> None:
    with open(path,"w",encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (por tetra)\n")
        idx=1
        for t in tetras:
            for vx in t.vertices():
                f.write(f"v {vx[0]:.6f} {vx[1]:.6f} {vx[2]:.6f}\n")
            f.write(f"f {idx} {idx+1} {idx+2}\n")
            f.write(f"f {idx} {idx+3} {idx+1}\n")
            f.write(f"f {idx+1} {idx+3} {idx+2}\n")
            f.write(f"f {idx} {idx+2} {idx+3}\n")
            idx+=4

def export_obj_malha(tetras: List[Tetra], path: str) -> None:
    verts, faces = _mesh_unificada(tetras)
    with open(path,"w",encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (malha unificada)\n")
        for v in verts: f.write(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
        for a,b,c in faces: f.write(f"f {a} {b} {c}\n")

# =========================
# Utilidades
# =========================
def arquivo_hashes(path: str):
    try:
        md5=hashlib.md5(); sha=hashlib.sha256()
        with open(path,"rb") as f:
            for chunk in iter(lambda:f.read(8192), b""):
                md5.update(chunk); sha.update(chunk)
        return {"md5": md5.hexdigest(), "sha256": sha.hexdigest()}
    except Exception:
        return None

def arquivo_tamanho_bytes(path: str):
    p=Path(path)
    try:
        return p.stat().st_size if p.exists() else None
    except Exception:
        return None

def fractal_stats(tetras: List[Tetra], nivel:int):
    verts, faces = _mesh_unificada(tetras)
    return {"vertices": len(verts), "faces": len(faces), "subdivisoes": nivel}

def salvar_json(payload: Dict[str,object], silent: bool):
    print(json.dumps(payload, ensure_ascii=False, indent=None if silent else 2))

# =========================
# CLI
# =========================
def build_argparser():
    p = argparse.ArgumentParser(description="KOBLLUX TETRA STORY — Narrativa + Fractal + Auditoria + Tema")
    # geração
    p.add_argument("--gerar", action="store_true")
    p.add_argument("--nivel", type=int, default=2)
    p.add_argument("--out"); p.add_argument("--out-mesh")
    # auditoria
    p.add_argument("--verify-hash"); p.add_argument("--verify-all", action="store_true")
    p.add_argument("--json-ref"); p.add_argument("--strict", action="store_true")
    # narrativa/IO
    p.add_argument("--no-color", action="store_true")
    p.add_argument("--silent", action="store_true")
    p.add_argument("--json", action="store_true")
    # tema
    p.add_argument("--theme", choices=["cosmico","noite","luz","terra","neutro"])
    p.add_argument("--theme-force", choices=["cosmico","noite","luz","terra","neutro"])
    p.add_argument("--auto-theme", dest="auto_theme", action="store_true", default=True)
    p.add_argument("--no-auto-theme", dest="auto_theme", action="store_false")
    return p

def format_size(n):
    if n is None: return ""
    f=float(n); units=["B","KB","MB","GB"]
    for u in units:
        if f<1024 or u=="GB": return (f"{int(f)} {u}" if u=="B" else f"{f:.1f} {u}")
        f/=1024

# =========================
# Principal
# =========================
def main(argv=None)->int:
    global C, NO_COLOR
    args = build_argparser().parse_args(argv)
    NO_COLOR = bool(args.no_color)

    # ===== tema: decidir =====
    context = {
        "has_369": any(d in str(args.nivel) for d in "369"),
        "many_try_except": False,
        "had_errors": False,
        "has_async": False,
        "focus_files": bool(args.out or args.out_mesh or args.verify_all or args.verify_hash),
    }
    origin, reason, theme = "auto", "sem sinal dominante", "neutro"
    if args.theme_force:
        theme, origin, reason = args.theme_force, "forcado", "sobrescrito por --theme-force"
    elif args.theme:
        theme, origin, reason = args.theme, "manual", "selecionado por --theme"
    elif args.auto_theme:
        theme, reason = detect_theme(context)
        origin = "auto"

    C = ansi_palette(theme, no_color=NO_COLOR)

    # ===== modos de verificação antecipados =====
    if args.verify_all or args.verify_hash:
        t0=time.perf_counter()
        ref_path = args.json_ref or "kobllux_last.json"
        try:
            ref = json.loads(Path(ref_path).read_text(encoding="utf-8"))
            hashes_ref = ref.get("hashes", {})
        except Exception:
            if not args.silent: print(C["c_red"](f"[erro] JSON de referência inválido ou ausente: {ref_path}"))
            payload={"status":"erro","codigo_saida":6,"mensagem":f"JSON inválido/ausente: {ref_path}",
                     "tema": theme_block(theme, origin, reason), "json_ref": ref_path}
            salvar_json(payload, silent=args.silent); return 6

        if args.verify_all:
            count_ok=count_div=count_abs=0; total_ok_bytes=0; results=[]
            for fname, hobj in hashes_ref.items():
                size = arquivo_tamanho_bytes(fname)
                if size is None:
                    count_abs+=1; results.append({"arquivo":fname,"status":"ausente","codigo":5 if args.strict else 6,"tamanho_bytes":None})
                    if not args.silent: print(C["c_red"](f"❌ ausente: {fname}") if args.strict else C["c_yellow"](f"⚠ ausente: {fname}"))
                    continue
                local = arquivo_hashes(fname)
                ok = local and local.get("md5")==hobj.get("md5") and local.get("sha256")==hobj.get("sha256")
                if ok:
                    count_ok+=1; total_ok_bytes+=size; results.append({"arquivo":fname,"status":"ok","codigo":0,"tamanho_bytes":size})
                    if not args.silent: print(C["c_green"](f"✅ verificado: {fname} ({format_size(size)})"))
                else:
                    count_div+=1; results.append({"arquivo":fname,"status":"divergente","codigo":5,"tamanho_bytes":size})
                    if not args.silent: print(C["c_red"](f"❌ divergente: {fname} ({format_size(size)})"))
            exit_code = 0 if (count_ok>0 and count_div==0 and (count_abs==0 or not args.strict)) else 5 if (count_div>0 or (args.strict and count_abs>0)) else 6 if count_abs>0 else 0
            if not args.silent:
                titulo = "Resumo verificação (STRICT)" if args.strict else "Resumo verificação"
                narrar(titulo, f"{count_ok} ok • {count_div} divergentes • {count_abs} ausentes")
            payload={"status":"ok" if exit_code==0 else "erro","codigo_saida":exit_code,
                     "tema": theme_block(theme, origin, reason),
                     "json_ref": ref_path,
                     "execution_time_sec": round(time.perf_counter()-t0,6),
                     "contagem":{"ok":count_ok,"divergentes":count_div,"ausentes":count_abs},
                     "tamanho_total_ok_bytes": total_ok_bytes,
                     "resultado_verify_all": results}
            salvar_json(payload, silent=args.silent)
            return exit_code

        # verify-hash único
        fname = args.verify_hash
        if fname not in hashes_ref:
            if not args.silent: print(C["c_red"](f"[erro] arquivo não registrado: {fname}"))
            payload={"status":"erro","codigo_saida":7,"mensagem":"Arquivo não registrado no JSON",
                     "tema": theme_block(theme, origin, reason),
                     "json_ref": ref_path, "arquivo": fname}
            salvar_json(payload, silent=args.silent); return 7
        size = arquivo_tamanho_bytes(fname)
        if size is None:
            if not args.silent: print(C["c_red"](f"[erro] arquivo ausente: {fname}"))
            payload={"status":"erro","codigo_saida":6,"mensagem":"Arquivo ausente",
                     "tema": theme_block(theme, origin, reason),
                     "json_ref": ref_path, "arquivo": fname}
            salvar_json(payload, silent=args.silent); return 6
        local = arquivo_hashes(fname); ok = local and local.get("md5")==hashes_ref[fname].get("md5") and local.get("sha256")==hashes_ref[fname].get("sha256")
        if not args.silent:
            print(C["c_green"](f"✅ Hash verificado: {fname} ({format_size(size)})") if ok else C["c_red"](f"❌ Hash divergente: {fname} ({format_size(size)})"))
        payload={"status":"ok" if ok else "erro","codigo_saida":0 if ok else 5,
                 "tema": theme_block(theme, origin, reason),
                 "arquivo": fname, "json_ref": ref_path, "tamanho_bytes": size,
                 "hash_ref": hashes_ref[fname], "hash_local": local}
        salvar_json(payload, silent=args.silent); return (0 if ok else 5)

    # ===== narrativa/geração =====
    t0=time.perf_counter()
    if not args.silent:
        if origin=="auto":
            print(C["c_accent"](f"[auto-theme] motivo: {reason} • tema: {theme}"))
        narrar("Prólogo Fractal (3-6-9 | Schumann ~7.83Hz | 0→7→♾️)",
               f"{C['c_blue']('Autoespelhamento')} • {C['c_green']('Ressonância')} • {C['c_yellow']('Emergência')} — uma só lei em camadas.")
    files=[]; stats=None; exit_code=0

    if args.gerar or args.out or args.out_mesh:
        if args.nivel<0:
            exit_code=3
            if not args.silent: print(C["c_red"]("[erro] nível deve ser >= 0"))
        else:
            if not args.silent:
                narrar("Geração — Sierpinski", f"Nível: {args.nivel}. Subdividindo...")
            tetras = gerar_sierpinski_nivel(args.nivel)
            if not args.silent: print(C["c_green"](f"[OK] Gerados {len(tetras)} tetraedros."))
            try:
                if args.out:
                    export_obj_por_tetra(tetras, args.out); files.append(args.out)
                    if not args.silent: print(C["c_blue"](f"[OK] OBJ (por tetra): {args.out}"))
                if args.out_mesh:
                    export_obj_malha(tetras, args.out_mesh); files.append(args.out_mesh)
                    if not args.silent: print(C["c_blue"](f"[OK] OBJ (malha): {args.out_mesh}"))
                if not files:
                    default=f"sierpinski_n{args.nivel}.obj"
                    export_obj_por_tetra(tetras, default); files.append(default)
                    if not args.silent: print(C["c_blue"](f"[OK] OBJ (por tetra): {default}"))
                stats = fractal_stats(tetras, args.nivel)
                if not args.silent:
                    narrar("Sumário Fractal", f"Vértices: {stats['vertices']} • Faces: {stats['faces']} • Subdivisões: {stats['subdivisoes']}")
            except Exception as e:
                exit_code=2
                if not args.silent: print(C["c_red"](f"[erro] Falha ao escrever: {e}"))

    # ===== JSON final =====
    if args.json or args.silent:
        hashes = {f:arquivo_hashes(f) for f in files if Path(f).exists()}
        sizes  = {f:arquivo_tamanho_bytes(f) for f in files if Path(f).exists()}
        payload={"status":"ok" if exit_code==0 else "erro",
                 "codigo_saida": exit_code,
                 "execution_time_sec": round(time.perf_counter()-t0,6),
                 "tema": theme_block(theme, origin, reason),
                 "arquivos_salvos": files,
                 "hashes": hashes, "tamanhos_bytes": sizes,
                 "estatisticas_fractais": stats}
        print(json.dumps(payload, ensure_ascii=False, indent=None if args.silent else 2))

    return exit_code

if __name__=="__main__":
    raise SystemExit(main())
