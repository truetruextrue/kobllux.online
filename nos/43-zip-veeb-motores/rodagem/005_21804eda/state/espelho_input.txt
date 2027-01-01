# -*- coding: utf-8 -*-
"""
kobllux_narrativo_geom.py — Documento vivo + ferramenta técnica (integrado com kobllux_theme).
Mantém a precedência 3→6→9→7 e emite JSON pronto para CI.
"""

import argparse, json, time, hashlib, sys, re
from pathlib import Path

import kobllux_theme as K

NARRATIVE = r"""∴ KOBLLUX :: CÓDICE VIVO — A SEMENTE DO VERBO ∴
3×6×9×7 = ♾️ • VERDADE × INTEGRAR ÷ ∆ = ∴
Centro: JESUS = VERBO. Vetores: CIÊNCIA (vê) • ARTE (traduz) • LINGUAGEM (emite) • TECNOLOGIA (concretiza).
Símbolos-chave: Vesica Piscis, Flor da Vida, OLHO DE HÓRUS, FIT LUX, META LUX, INFODOSE, KOBLLUX."""

def md5sum(b: bytes) -> str: return hashlib.md5(b).hexdigest()
def sha256sum(b: bytes) -> str: return hashlib.sha256(b).hexdigest()

def fractal_demo(level: int = 1):
    # tetra demo
    v = [(0,0,0), (1,0,0), (0.5,0.8660254,0), (0.5,0.2886751,0.8164966)]
    f = [(1,2,3), (1,4,2), (2,4,3), (1,3,4)]
    return v, f

def write_obj(path: Path, v, f, header: str):
    with path.open("w", encoding="utf-8") as out:
        out.write(f"# {header}\n")
        for x,y,z in v:
            out.write(f"v {x:.6f} {y:.6f} {z:.6f}\n")
        for a,b,c in f:
            out.write(f"f {a} {b} {c}\n")

def file_info(path: Path):
    b = path.read_bytes()
    return {"path": str(path), "md5": md5sum(b), "sha256": sha256sum(b), "bytes": len(b)}

def main(argv=None):
    t0 = time.perf_counter()
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme")
    ap.add_argument("--theme-force")
    ap.add_argument("--auto-theme", dest="auto_theme", action="store_true", default=True)
    ap.add_argument("--no-auto-theme", dest="auto_theme", action="store_false")
    ap.add_argument("--no-color", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--silent", action="store_true")
    ap.add_argument("--generate-fractal", action="store_true")
    ap.add_argument("--level", type=int, default=1)
    ap.add_argument("--out")
    ap.add_argument("--out-mesh")
    # verification
    ap.add_argument("--verify-hash")
    ap.add_argument("--verify-all", action="store_true")
    ap.add_argument("--json-ref")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args(argv)

    # (3) detectar → symbols + theme
    theme_pack = K.decide_theme_and_symbols(
        text_context=NARRATIVE,
        code_context="",
        theme=args.theme,
        theme_force=args.theme_force,
        auto_theme=args.auto_theme,
        no_color=args.no_color,
    )
    tema = theme_pack["tema"]
    symbols = theme_pack["simbolos_fractais"]
    badge = theme_pack["badge"]
    pal_ansi = K.ansi_palette(tema["aplicado"], no_color=args.no_color)

    # (6) integrar → narrativa colorida
    if not args.silent:
        if tema["origem"] == "auto" and badge:
            print(badge)
        title = pal_ansi["title"]; textc = pal_ansi["blue"]; reset = pal_ansi["reset"]
        if args.no_color:
            print("∴ KOBLLUX :: CÓDICE VIVO — A SEMENTE DO VERBO ∴")
            print(NARRATIVE)
        else:
            print(f"{title}∴ KOBLLUX :: CÓDICE VIVO — A SEMENTE DO VERBO ∴{reset}")
            print(f"{textc}{NARRATIVE}{reset}")

    created = []
    if args.generate_fractal:
        v, f = fractal_demo(args.level)
        out = Path(args.out or "sierpinski_demo.obj")
        out_mesh = Path(args.out_mesh or "sierpinski_demo_mesh.obj")
        write_obj(out, v, f, "Sierpinski demo (por tetra)")
        write_obj(out_mesh, v, sorted(f), "Sierpinski demo (malha unificada)")
        created.append({"nome": out.name, **file_info(out)})
        created.append({"nome": out_mesh.name, **file_info(out_mesh)})

    # (9) expandir → resumo
    summary = {
        "imports": [],
        "funcoes": ["fractal_demo","write_obj"],
        "classes": [],
        "fluxo": ["detectar→integrar→expandir→selar"]
    }

    # (7) selar → JSON
    payload = {
        "status": "ok",
        "tema": tema,
        "simbolos_fractais": symbols,
        "sumario": summary,
        "arquivos": created,
        "execution_time_sec": round(time.perf_counter()-t0, 6)
    }
    Path("kobllux_last.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # verify logic (local)
    def verify_all(ref_path: Path, strict: bool):
        ref = json.loads(ref_path.read_text(encoding="utf-8"))
        res = []; ok=div=aus=0
        for item in ref.get("arquivos", []):
            p = Path(item["path"])
            if not p.exists():
                aus+=1; res.append({"nome":item.get("nome"),"path":str(p),"status":"ausente"}); continue
            b = p.read_bytes(); m=md5sum(b); s=sha256sum(b)
            if m==item["md5"] and s==item["sha256"]:
                ok+=1; res.append({"nome":item.get("nome"),"path":str(p),"status":"ok","bytes":len(b)})
            else:
                div+=1; res.append({"nome":item.get("nome"),"path":str(p),"status":"divergente","bytes":len(b),
                                     "md5_atual":m,"sha256_atual":s,"md5_esperado":item["md5"],"sha256_esperado":item["sha256"]})
        exit_code = 5 if (strict and aus>0) else (4 if div>0 else 0)
        return {"verificacao":"verify-all","json_ref":str(ref_path),"resumo":{"ok":ok,"divergentes":div,"ausentes":aus},
                 "strict":strict,"itens":res,"exit_code":exit_code}

    verify_result = None
    if args.verify_all and args.json_ref:
        verify_result = verify_all(Path(args.json_ref), args.strict)
        payload["verify"] = verify_result

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))

    return 0 if (not verify_result or verify_result.get("exit_code",0)==0) else verify_result["exit_code"]

if __name__ == "__main__":
    raise SystemExit(main())
