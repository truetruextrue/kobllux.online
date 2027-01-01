# kobllux_narrativo_geom.py
# -*- coding: utf-8 -*-
"""
KOBLLUX — Narrativo Geométrico
Integra:
- Narrativa colorida (ANSI) com tema manual/auto (cosmico/noite/luz/terra/neutro)
- Geração opcional de fractal OBJ (Sierpinski tetraedro)
- Emissão de JSON para CI (hashes MD5/SHA256, tamanhos, tempo, símbolos, tema)
- Verificações: --verify-hash, --verify-all, --json-ref, --strict
Assinatura: 3 × 6 × 9 × 7 = ♾️  |  VERDADE × INTEGRAR ÷ ∆ = ∴
"""
from __future__ import annotations
import argparse, hashlib, json, time, sys, os, math
from pathlib import Path
from typing import List, Tuple, Dict, Any, Set

from kobllux_theme import detect_theme, palette, apply_title

DOC = """O VERBO E A ÁGUA — Do Átomo ao Espírito — uma ponte diária
(versão embarcada para narração colorida)
"""

# ------------------ Geometria / OBJ ------------------
Vec3 = Tuple[float,float,float]
Face = Tuple[int,int,int]

def tetra_base()->List[Vec3]:
    s = (2.0**0.5)/2.0
    return [( s,  0.0, -1.0/3.0),
            (-s,  0.0, -1.0/3.0),
            (0.0,  s,   2.0/3.0),
            (0.0, -s,   2.0/3.0)]

FACES_T = [(0,1,2),(0,3,1),(1,3,2),(0,2,3)]

class Tetra:
    def __init__(self, v0:Vec3,v1:Vec3,v2:Vec3,v3:Vec3):
        self.v0,self.v1,self.v2,self.v3 = v0,v1,v2,v3
    def verts(self)->List[Vec3]:
        return [self.v0,self.v1,self.v2,self.v3]
    def subs(self)->List["Tetra"]:
        v = self.verts()
        def mid(a,b): return ((a[0]+b[0])/2.0,(a[1]+b[1])/2.0,(a[2]+b[2])/2.0)
        m01,m02,m03 = mid(v[0],v[1]), mid(v[0],v[2]), mid(v[0],v[3])
        m12,m13,m23 = mid(v[1],v[2]), mid(v[1],v[3]), mid(v[2],v[3])
        return [Tetra(v[0],m01,m02,m03),
                Tetra(m01,v[1],m12,m13),
                Tetra(m02,m12,v[2],m23),
                Tetra(m03,m13,m23,v[3])]

def gerar_sierpinski(nivel:int)->List[Tetra]:
    v = tetra_base()
    t = [Tetra(v[0],v[1],v[2],v[3])]
    for _ in range(nivel):
        nxt = []
        for x in t: nxt.extend(x.subs())
        t = nxt
    return t

def export_obj_por_tetra(tetras:List[Tetra], path:str)->None:
    with open(path,"w",encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (por tetra)\n")
        idx = 1
        for t in tetras:
            vs = t.verts()
            for vx in vs: f.write(f"v {vx[0]:.6f} {vx[1]:.6f} {vx[2]:.6f}\n")
            f.write(f"f {idx} {idx+1} {idx+2}\n")
            f.write(f"f {idx} {idx+3} {idx+1}\n")
            f.write(f"f {idx+1} {idx+3} {idx+2}\n")
            f.write(f"f {idx} {idx+2} {idx+3}\n")
            idx += 4

def export_obj_malha(tetras:List[Tetra], path:str)->None:
    vert_map: Dict[Vec3,int] = {}
    verts: List[Vec3] = []
    faces: Set[Tuple[int,int,int]] = set()
    def add_v(v:Vec3)->int:
        if v in vert_map: return vert_map[v]
        i = len(verts)+1
        vert_map[v]=i; verts.append(v); return i
    def canon(a,b,c): return tuple(sorted((a,b,c)))
    for t in tetras:
        ids = [add_v(vx) for vx in t.verts()]
        for (i,j,k) in FACES_T:
            faces.add(canon(ids[i],ids[j],ids[k]))
    with open(path,"w",encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (malha unificada)\n")
        for v in verts: f.write(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
        for (a,b,c) in faces: f.write(f"f {a} {b} {c}\n")

# ------------------ Util ------------------
def md5_sha256_of_file(p:Path)->Tuple[str,str,int]:
    b = p.read_bytes()
    return hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest(), len(b)

def human_bytes(n:int)->str:
    units = ["B","KB","MB","GB","TB"]
    i=0; x=float(n)
    while x>=1024 and i<len(units)-1:
        x/=1024; i+=1
    return f"{x:.2f} {units[i]}"

# ------------------ Verificações ------------------
def verify_hash_single(target:str, ref_json:Dict[str,Any])->Dict[str,Any]:
    # procura o arquivo no bloco "arquivos" do JSON
    found=None
    for key,val in ref_json.get("arquivos",{}).items():
        if Path(val.get("path","")).name == Path(target).name:
            found = val; break
    result = {"file": target, "present": False, "match": False, "expected": None, "got": None, "size_bytes": None}
    p = Path(target)
    if not p.exists(): return result
    md5, sha, size = md5_sha256_of_file(p)
    result["present"]=True; result["got"]={"md5":md5,"sha256":sha}
    result["size_bytes"]=size
    if found:
        result["expected"]={"md5":found.get("md5"),"sha256":found.get("sha256")}
        result["match"] = (md5==found.get("md5") and sha==found.get("sha256"))
    return result

def verify_all(ref_json:Dict[str,Any])->Dict[str,Any]:
    items = []
    missing=0; diverge=0; ok=0
    for key,val in ref_json.get("arquivos",{}).items():
        path = val.get("path"); name = Path(path).name
        res = verify_hash_single(name, ref_json)
        items.append(res)
        if not res["present"]: missing+=1
        elif not res["match"]: diverge+=1
        else: ok+=1
    return {"items": items, "summary": {"ok": ok, "divergentes": diverge, "ausentes": missing}}

# ------------------ CLI ------------------
def build_parser():
    p = argparse.ArgumentParser(description="KOBLLUX Narrativo Geométrico")
    p.add_argument("--generate-fractal", action="store_true")
    p.add_argument("--level", type=int, default=1)
    p.add_argument("--out", help="Salvar OBJ por tetra")
    p.add_argument("--out-mesh", help="Salvar OBJ malha unificada")
    p.add_argument("--json", action="store_true", help="Emitir JSON mesmo em modo narrativo")
    p.add_argument("--silent", action="store_true", help="Sem narrativa; ideal CI")
    p.add_argument("--no-color", action="store_true")
    # temas
    p.add_argument("--theme", choices=["cosmico","noite","luz","terra","neutro"])
    p.add_argument("--theme-force", choices=["cosmico","noite","luz","terra","neutro"])
    p.add_argument("--auto-theme", action="store_true", default=True)
    p.add_argument("--no-auto-theme", dest="auto_theme", action="store_false")
    # verificações
    p.add_argument("--verify-hash", help="Verifica um arquivo específico contra JSON de referência")
    p.add_argument("--verify-all", action="store_true", help="Valida todos os arquivos do JSON de referência")
    p.add_argument("--json-ref", help="Caminho do JSON de referência")
    p.add_argument("--strict", action="store_true", help="Em verify-all, falha (código 5) se houver ausentes")
    return p

def main(argv=None)->int:
    t0=time.perf_counter()
    args = build_parser().parse_args(argv)

    # Tema
    raw_context = DOC + "\n--flags-- " + " ".join(sys.argv[1:])
    auto_t, motivo = detect_theme(raw_context) if args.auto_theme else ("neutro","auto-theme desativado")
    chosen = args.theme_force or args.theme or auto_t
    pal = palette(chosen, no_color=args.no_color)

    # Narrativa
    if not args.silent:
        title = apply_title("∴ KOBLLUX — O VERBO E A ÁGUA ∴", pal)
        print(title)
        print(DOC)
        if args.auto_theme and not args.theme and not args.theme_force:
            print(f'{pal["yellow"]}[auto-theme]{pal["reset"]} motivo: {motivo} • tema: {chosen}')

    # Gera fractal (opcional)
    files = {}
    if args.generate_fractal:
        tetras = gerar_sierpinski(max(0,args.level))
        if args.out:
            export_obj_por_tetra(tetras, args.out)
            md5,sha,sz = md5_sha256_of_file(Path(args.out))
            files["obj_por_tetra"] = {"path": str(Path(args.out).resolve()), "md5": md5, "sha256": sha, "bytes": sz}
            if not args.silent:
                print(f'{pal["blue"]}[OK]{pal["reset"]} OBJ por tetra salvo em: {args.out} ({human_bytes(sz)})')
        if args.out_mesh:
            export_obj_malha(tetras, args.out_mesh)
            md5,sha,sz = md5_sha256_of_file(Path(args.out_mesh))
            files["obj_malha"] = {"path": str(Path(args.out_mesh).resolve()), "md5": md5, "sha256": sha, "bytes": sz}
            if not args.silent:
                print(f'{pal["blue"]}[OK]{pal["reset"]} OBJ malha salvo em: {args.out_mesh} ({human_bytes(sz)})')
        # fallback se nenhum out foi dado
        if not args.out and not args.out_mesh:
            default = f"sierpinski_n{args.level}.obj"
            export_obj_por_tetra(tetras, default)
            md5,sha,sz = md5_sha256_of_file(Path(default))
            files["obj_por_tetra"] = {"path": str(Path(default).resolve()), "md5": md5, "sha256": sha, "bytes": sz}
            if not args.silent:
                print(f'{pal["blue"]}[OK]{pal["reset"]} OBJ por tetra salvo em: {default} ({human_bytes(sz)})')

    # JSON base
    symbols = []
    if "3×6×9×7" in DOC or "3-6-9" in DOC or "3‑6‑9" in DOC: symbols.append("3×6×9×7")
    if "infodose" in DOC.lower(): symbols.append("infodose")
    if "batismo" in DOC.lower(): symbols.append("batismo")

    report = {
        "status":"ok",
        "tema":{
            "aplicado": chosen,
            "origem": "auto" if (args.auto_theme and not args.theme and not args.theme_force) else ("manual-force" if args.theme_force else "manual"),
            "motivo": motivo,
            "paleta": {} # omitimos códigos ANSI no JSON
        },
        "simbolos_fractais": symbols,
        "arquivos": files,
        "execution_time_sec": round(time.perf_counter()-t0,6)
    }

    # --- Verificações ---
    exit_code = 0
    verify_output = None
    ref = None
    if args.json_ref:
        try:
            ref = json.loads(Path(args.json_ref).read_text(encoding="utf-8"))
        except Exception as e:
            print(f"[ERRO] Falha ao ler JSON de referência: {e}", file=sys.stderr)
            return 2

    if args.verify_hash:
        if not ref:
            print("[ERRO] --verify-hash requer --json-ref", file=sys.stderr)
            return 2
        verify_output = {"single": verify_hash_single(args.verify_hash, ref)}
        if not verify_output["single"]["present"] or not verify_output["single"]["match"]:
            exit_code = 4  # divergência única
        report["verify"] = verify_output

    if args.verify_all:
        if not ref:
            print("[ERRO] --verify-all requer --json-ref", file=sys.stderr)
            return 2
        verify_output = verify_all(ref)
        report["verify"] = verify_output
        div = verify_output["summary"]["divergentes"]
        miss = verify_output["summary"]["ausentes"]
        if div>0: exit_code = 4
        if args.strict and miss>0: exit_code = 5  # falha por ausentes em modo estrito

        if not args.silent:
            ok = verify_output["summary"]["ok"]
            print(f'{pal["green"]}[verify-all]{pal["reset"]} ok={ok} divergentes={div} ausentes={miss}')

    # Emitir JSON quando pedido, ou sempre em modo silent
    if args.json or args.silent:
        print(json.dumps(report, ensure_ascii=False, indent=2))

    return exit_code

if __name__ == "__main__":
    sys.exit(main())
