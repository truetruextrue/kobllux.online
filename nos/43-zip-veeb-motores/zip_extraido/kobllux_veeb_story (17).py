
# -*- coding: utf-8 -*-
"""
kobllux_veeb_story.py — Códice Narrativo com Tema KOBLLUX
- Lê um arquivo Python (opcional) e narra a "história" do código em cores.
- Detecta símbolos (3-6-9, try/except, async/yield) e aplica tema (auto ou manual).
- Exporta JSON com tema{...}, símbolos, e um sumário simples (imports, defs, classes).
"""

import argparse, ast, json, sys, time
from pathlib import Path
from typing import Dict, List, Optional

from kobllux_theme import ansi_palette, detect_theme, theme_block

C = ansi_palette("neutro", no_color=False)
NO_COLOR=False

def narrar(titulo: str, texto: str):
    barra="─"*76
    print("\n"+barra); print(C["c_title"]("✦ "+titulo)); print(barra)
    print(texto.rstrip()+"\n")

def analyze_python(src: str) -> Dict[str, object]:
    """Analisa o código: conta imports, defs, classes, try/except, async/yield, números (3/6/9)."""
    tree = ast.parse(src)
    data = {"imports":0,"functions":0,"classes":0,"try":0,"except":0,"async":0,"yield":0,"nums_369":0}
    class V(ast.NodeVisitor):
        def visit_Import(self,n): data["imports"]+=1
        def visit_ImportFrom(self,n): data["imports"]+=1
        def visit_FunctionDef(self,n): data["functions"]+=1; self.generic_visit(n)
        def visit_AsyncFunctionDef(self,n): data["functions"]+=1; data["async"]+=1; self.generic_visit(n)
        def visit_ClassDef(self,n): data["classes"]+=1; self.generic_visit(n)
        def visit_Try(self,n): data["try"]+=1; data["except"] += len(n.handlers); self.generic_visit(n)
        def visit_Yield(self,n): data["yield"]+=1
        def visit_Constant(self,n):
            if isinstance(n.value,(int,float)) and any(d in str(n.value) for d in "369"):
                data["nums_369"]+=1
    V().visit(tree)
    return data

def symbols_from_stats(stats: Dict[str,int]) -> List[str]:
    syms=[]
    if stats["nums_369"]>0: syms.append("padrão 3-6-9")
    if stats["try"]+stats["except"]>=2: syms.append("noite (muitos try/except)")
    if stats["async"]>0 or stats["yield"]>0: syms.append("fluxo (async/yield)")
    return syms or ["neutro"]

def build_argparser():
    p=argparse.ArgumentParser(description="KOBLLUX VEEB STORY — Códice com Tema")
    p.add_argument("arquivo", nargs="?", help="arquivo .py a narrar (opcional)")
    p.add_argument("--no-color", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--silent", action="store_true")
    # tema
    p.add_argument("--theme", choices=["cosmico","noite","luz","terra","neutro"])
    p.add_argument("--theme-force", choices=["cosmico","noite","luz","terra","neutro"])
    p.add_argument("--auto-theme", dest="auto_theme", action="store_true", default=True)
    p.add_argument("--no-auto-theme", dest="auto_theme", action="store_false")
    return p

def main(argv=None)->int:
    global C, NO_COLOR
    args = build_argparser().parse_args(argv)
    NO_COLOR=bool(args.no_color)
    t0=time.perf_counter()

    # preparar contexto via análise rápida
    src=""; stats={"imports":0,"functions":0,"classes":0,"try":0,"except":0,"async":0,"yield":0,"nums_369":0}
    if args.arquivo and Path(args.arquivo).exists():
        src = Path(args.arquivo).read_text(encoding="utf-8", errors="ignore")
        try: stats = analyze_python(src)
        except Exception: pass

    context = {
        "has_369": stats["nums_369"]>0,
        "many_try_except": (stats["try"]+stats["except"])>=2,
        "had_errors": False,
        "has_async": (stats["async"]>0 or stats["yield"]>0),
        "focus_files": False,
    }
    origin, reason, theme = "auto", "sem sinal dominante", "neutro"
    if args.theme_force:
        theme, origin, reason = args.theme_force, "forcado", "sobrescrito por --theme-force"
    elif args.theme:
        theme, origin, reason = args.theme, "manual", "selecionado por --theme"
    elif args.auto_theme:
        theme, reason = detect_theme(context); origin="auto"

    C = ansi_palette(theme, no_color=NO_COLOR)

    # narrativa
    if not args.silent:
        if origin=="auto":
            print(C["c_accent"](f"[auto-theme] motivo: {reason} • tema: {theme}"))
        narrar("KOBLLUX VEEB STORY — O Códice que Explica",
               f"{C['c_blue']('Padrões (3-6-9)')}, {C['c_green']('Ressonância (imports/fluxo)')} e {C['c_yellow']('Emergência (ciclos/retornos)')} viram história.")
        if args.arquivo:
            narrar("Sumário do Código",
                   f"imports: {stats['imports']} • funções: {stats['functions']} • classes: {stats['classes']} • try/except: {stats['try']}/{stats['except']} • async/yield: {stats['async']}/{stats['yield']} • nums_369: {stats['nums_369']}")

    # JSON opcional
    if args.json or args.silent:
        payload={"status":"ok","codigo_saida":0,
                 "execution_time_sec": round(time.perf_counter()-t0,6),
                 "tema": theme_block(theme, origin, reason),
                 "arquivo": args.arquivo,
                 "simbolos_fractais": symbols_from_stats(stats),
                 "sumario": stats}
        print(json.dumps(payload, ensure_ascii=False, indent=None if args.silent else 2))

    return 0

if __name__=="__main__":
    raise SystemExit(main())
