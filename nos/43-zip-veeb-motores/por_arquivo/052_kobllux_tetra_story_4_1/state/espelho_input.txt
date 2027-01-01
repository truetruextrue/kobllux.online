
# -*- coding: utf-8 -*-
"""
KOBLLUX TETRA STORY — Instrumento Geométrico + Documento Narrativo
Rodando, ele exibe a NARRATIVA com cores ANSI e, opcionalmente, GERA o fractal (Sierpinski Tetrahedron).
"""

import argparse
import json
import math
from dataclasses import dataclass
from typing import List, Tuple, Iterable, Dict, Set

# =========================
# ANSI / Cores
# =========================
ANSI = {
    "RESET": "\033[0m",
    "TITLE": "\033[95m",     # magenta
    "BLUE": "\033[94m",      # autoespelhamento (3-6-9)
    "GREEN": "\033[92m",     # ressonância (vida/conexão)
    "YELLOW": "\033[93m",    # decisão/ciclo (0→7→♾️)
    "BOLD": "\033[1m",
    "DIM": "\033[2m",
}

NO_COLOR = False
SILENT = False

def say(txt: str, key: str | None = None):
    if SILENT:
        return
    if key:
        say(txt, key))
    else:
        say(txt)

def color(txt: str, key: str) -> str:
    if NO_COLOR:  # respeita --no-color
        return txt
    return f"{ANSI.get(key,'')}{txt}{ANSI['RESET']}"

def narrar(titulo: str, texto: str) -> None:
    if SILENT:
        return
    barra = "─" * 76
    say("\n" + barra)
    say("✦ " + titulo, "TITLE")
    say(barra)
    say(texto.strip() + "\n")

# =========================
# Narrativa KOBLLUX V.E.E.B
# =========================
def prologo_kobllux():
    narrar("Prólogo Fractal (3-6-9 | Schumann ~7.83Hz | 0→7→♾️)",
    f"""
    Esta jornada segue três princípios vivos:
      {color("1) Autoespelhamento Quântico (3-6-9)", "BLUE")} — padrões se repetem em todas as escalas.
      {color("2) Ressonância Harmônica (Schumann ~7.83Hz)", "GREEN")} — frequências alinham som, luz e geometria.
      {color("3) Emergência Cíclica (0→7→♾️)", "YELLOW")} — estruturas surgem do 0 e retornam após o ciclo.
    As cores guiam a leitura: Azul (padrões), Verde (conexões), Amarelo (decisões/ciclos).
    """)

def registro_de_hoje():
    narrar("KOBLLUX V.E.E.B — Registro de Hoje",
    f"""
    {color("Movimento", "BLUE")} — erguemos a Pirâmide Base Trina (Tetraedro) e lhe demos lei de autoespelhamento (Sierpinski).
    {color("Motivo", "GREEN")} — registrar a trindade geométrica em coordenadas para contemplação em qualquer leitor 3D.
    {color("Objetivo", "YELLOW")} — oferecer um instrumento que gere níveis e exporte OBJ (cristal ou malha unificada).
    {color("Conclusão", "TITLE")} — o script foi selado: calcula e narra a forma, mantendo o centro silencioso vivo.
    """)

def fabula_da_piramide():
    narrar("A Pirâmide que se Lembra de Si",
    f"""
    {color("A — Atribuir:", "BLUE")} o tetraedro regular recebe nomes: v0, v1, v2, v3 (substância do espaço).
    {color("E — Escolher:", "YELLOW")} a regra sagrada remove o centro e preserva quatro câmaras nos cantos.
    {color("I — Iterar:", "GREEN")} nível n vibra 4^n sub-pirâmides — o gesto se repete como um mantra numérico.
    {color("O — Organizar:", "TITLE")} duas bibliotecas: OBJ por tetra (cristal) ou OBJ malha unificada (uma só pele).
    {color("U — Unir:", "BLUE")} identidade + jornada = Base gravada; o caminho vira memória navegável.
    """)

# =========================
# Geometria / Fractal (Sierpinski Tetrahedron)
# =========================
Vec3 = Tuple[float, float, float]

def tetra_base() -> List[Vec3]:
    s = math.sqrt(2.0) / 2.0  # aresta ~1
    return [
        ( s,  0.0, -1.0/3.0),
        (-s,  0.0, -1.0/3.0),
        (0.0,  s,   2.0/3.0),
        (0.0, -s,   2.0/3.0),
    ]

@dataclass(frozen=True)
class Tetra:
    v0: Vec3; v1: Vec3; v2: Vec3; v3: Vec3
    def vertices(self) -> List[Vec3]:
        return [self.v0, self.v1, self.v2, self.v3]
    def sub_tetras(self) -> List['Tetra']:
        v = self.vertices()
        def mid(a: Vec3, b: Vec3) -> Vec3:
            return ((a[0]+b[0])/2.0, (a[1]+b[1])/2.0, (a[2]+b[2])/2.0)
        m01, m02, m03 = mid(v[0],v[1]), mid(v[0],v[2]), mid(v[0],v[3])
        m12, m13, m23 = mid(v[1],v[2]), mid(v[1],v[3]), mid(v[2],v[3])
        return [
            Tetra(v[0], m01, m02, m03),
            Tetra(m01, v[1], m12, m13),
            Tetra(m02, m12, v[2], m23),
            Tetra(m03, m13, m23, v[3]),
        ]

def gerar_sierpinski_nivel(nivel: int) -> List[Tetra]:
    v = tetra_base()
    tetras = [Tetra(v[0], v[1], v[2], v[3])]
    for _ in range(nivel):
        prox: List[Tetra] = []
        for t in tetras:
            prox.extend(t.sub_tetras())
        tetras = prox
    return tetras

def export_obj_por_tetra(tetras: List[Tetra], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (por tetra)\n")
        idx = 1
        for t in tetras:
            vs = t.vertices()
            for vx in vs:
                f.write(f"v {vx[0]:.6f} {vx[1]:.6f} {vx[2]:.6f}\n")
            f.write(f"f {idx} {idx+1} {idx+2}\n")
            f.write(f"f {idx} {idx+3} {idx+1}\n")
            f.write(f"f {idx+1} {idx+3} {idx+2}\n")
            f.write(f"f {idx} {idx+2} {idx+3}\n")
            idx += 4

def export_obj_malha(tetras: List[Tetra], path: str) -> None:
    vert_map: Dict[Vec3, int] = {}
    verts: List[Vec3] = []
    faces: Set[Tuple[int,int,int]] = set()

    def add_vertex(v: Vec3) -> int:
        if v in vert_map: return vert_map[v]
        vert_map[v] = len(verts)+1
        verts.append(v)
        return vert_map[v]

    def canonical_face(a: int, b: int, c: int) -> Tuple[int,int,int]:
        return tuple(sorted((a,b,c)))

    # faces do tetra base (índices locais 0..3)
    FACES_TETRA = [(0,1,2),(0,3,1),(1,3,2),(0,2,3)]

    for t in tetras:
        vs = t.vertices()
        idxs = [add_vertex(vx) for vx in vs]
        for (i,j,k) in FACES_TETRA:
            faces.add(canonical_face(idxs[i], idxs[j], idxs[k]))

    with open(path, "w", encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (malha unificada)\n")
        for v in verts:
            f.write(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
        for (a,b,c) in faces:
            f.write(f"f {a} {b} {c}\n")

# =========================
# CLI
# =========================
def build_argparser():
    p = argparse.ArgumentParser(description="KOBLLUX TETRA STORY — Narrativa + Fractal (Sierpinski)")
    p.add_argument("--gerar", action="store_true", help="Gerar o fractal (além da narrativa).")
    p.add_argument("--nivel", type=int, default=2, help="Nível do fractal (0..N).")
    p.add_argument("--out", help="Salvar OBJ (por tetra). Ex.: sierpinski_n2.obj")
    p.add_argument("--out-mesh", help="Salvar OBJ (malha unificada). Ex.: sierpinski_mesh_n2.obj")
    p.add_argument("--no-color", action="store_true", help="Desativar cores ANSI na saída.")
    p.add_argument("--silent", action="store_true", help="Só fractal (silencioso, sem narrativa).")
    p.add_argument("--so-fractal", action="store_true", help="Alias de --silent.")
    p.add_argument("--silent", "--so-fractal", action="store_true", dest="silent", help="Modo só fractal (sem narrativa).")
    return p

def main(argv=None) -> int:
    global NO_COLOR
    args = build_argparser().parse_args(argv)
    NO_COLOR = bool(args.no_color)

    # Narrativa (a menos que seja modo silencioso)
    if not args.silent:
        prologo_kobllux()
        registro_de_hoje()
        fabula_da_piramide()

    # Geração opcional
    if args.gerar or args.out or args.out_mesh:
        if args.nivel < 0:
            raise SystemExit("nivel deve ser >= 0")
        narrar("Geração — Sierpinski Tetrahedron",
        f"Nível solicitado: {args.nivel}. Iniciando subdivisão e registro...")
        tetras = gerar_sierpinski_nivel(args.nivel)
        say(f"[OK] Gerados {len(tetras)} tetraedros (nível={args.nivel}).", "GREEN"))

        wrote_any = False
        if args.out:
            export_obj_por_tetra(tetras, args.out)
            say(f"[OK] OBJ (por tetra) salvo em: {args.out}", "BLUE"))
            wrote_any = True
        if args.out_mesh:
            export_obj_malha(tetras, args.out_mesh)
            say(f"[OK] OBJ (malha unificada) salvo em: {args.out_mesh}", "BLUE"))
            wrote_any = True

        if not wrote_any:
            default = f"sierpinski_n{args.nivel}.obj"
            export_obj_por_tetra(tetras, default)
            say(f"[OK] OBJ (por tetra) salvo em: {default}", "BLUE"))

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
