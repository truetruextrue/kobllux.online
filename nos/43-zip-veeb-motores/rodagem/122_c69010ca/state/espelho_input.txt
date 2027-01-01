
# -*- coding: utf-8 -*-
"""
FRACTAL — Pirâmide Base Trina (Tetraedro • Sólido Platônico)
Gera o Sierpinski Tetrahedron (pirâmide fractal) com base triangular (trindade).
- Nível 0: 1 tetraedro
- Nível n: 4^n tetraedros menores (autoespelhamento 3-6-9 ecoa na estrutura)

Saídas:
1) OBJ por tetraedro (rápido): cada sub-tetraedro é exportado separadamente
2) OBJ mesclado (faces unificadas): útil para impressão/visualização limpa

Uso (terminal):
    python tetra_fractal.py --nivel 3 --out sierpinski_n3.obj
    python tetra_fractal.py --nivel 3 --out-mesh sierpinski_mesh_n3.obj

Observação: coordenadas centradas e normalizadas (aresta ≈ 1).
"""

from dataclasses import dataclass
from typing import List, Tuple, Iterable, Dict, Set
import argparse

Vec3 = Tuple[float, float, float]
Face = Tuple[int, int, int]  # triângulos

# -----------------------------
# Geometria do Tetraedro Base
# -----------------------------
# Tetraedro regular centrado no (0,0,0), aresta ~ 1
# Construído a partir de vértices de um tetraedro regular:
# Referência: um conjunto de 4 vértices equidistantes.
def tetra_base() -> List[Vec3]:
    # Vértices de um tetraedro regular centrado
    # Fonte: distribuição simétrica com distância igual entre pares
    s = math.sqrt(2.0) / 2.0  # escala para aresta ~1
    return [
        ( s,  0.0, -1.0/3.0),
        (-s,  0.0, -1.0/3.0),
        (0.0,  s,   2.0/3.0),
        (0.0, -s,   2.0/3.0),
    ]

FACES_TETRA = [
    (0,1,2),
    (0,3,1),
    (1,3,2),
    (0,2,3),
]

@dataclass(frozen=True)
class Tetra:
    v0: Vec3
    v1: Vec3
    v2: Vec3
    v3: Vec3

    def vertices(self) -> List[Vec3]:
        return [self.v0, self.v1, self.v2, self.v3]

    def sub_tetras(self) -> List['Tetra']:
        # Sierpinski: subdivide nas metades dos segmentos a partir de cada vértice
        v = self.vertices()
        # midpoint helper
        def mid(a: Vec3, b: Vec3) -> Vec3:
            return ((a[0]+b[0])/2.0, (a[1]+b[1])/2.0, (a[2]+b[2])/2.0)
        # midpoints das arestas do tetraedro
        m01 = mid(v[0], v[1])
        m02 = mid(v[0], v[2])
        m03 = mid(v[0], v[3])
        m12 = mid(v[1], v[2])
        m13 = mid(v[1], v[3])
        m23 = mid(v[2], v[3])

        # 4 sub-tetraedros nos cantos (o central é removido no Sierpinski)
        return [
            Tetra(v[0], m01, m02, m03),
            Tetra(m01, v[1], m12, m13),
            Tetra(m02, m12, v[2], m23),
            Tetra(m03, m13, m23, v[3]),
        ]

# -----------------------------
# Geração recursiva
# -----------------------------
def gerar_sierpinski_nivel(nivel: int) -> List[Tetra]:
    v = tetra_base()
    root = Tetra(v[0], v[1], v[2], v[3])
    tetras = [root]
    for _ in range(nivel):
        prox: List[Tetra] = []
        for t in tetras:
            prox.extend(t.sub_tetras())
        tetras = prox
    return tetras

# -----------------------------
# Export OBJ (1) — um tetra por vez
# -----------------------------
def export_obj_por_tetra(tetras: List[Tetra], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (por tetra)\n")
        idx = 1
        for t in tetras:
            vs = t.vertices()
            for vx in vs:
                f.write(f"v {vx[0]:.6f} {vx[1]:.6f} {vx[2]:.6f}\n")
            # faces usam índices relativos ao bloco atual
            f.write(f"f {idx} {idx+1} {idx+2}\n")
            f.write(f"f {idx} {idx+3} {idx+1}\n")
            f.write(f"f {idx+1} {idx+3} {idx+2}\n")
            f.write(f"f {idx} {idx+2} {idx+3}\n")
            idx += 4

# -----------------------------
# Export OBJ (2) — malha mesclada (faces unificadas)
# -----------------------------
def export_obj_malha(tetras: List[Tetra], path: str) -> None:
    # Deduplicar vértices por coordenada e faces por triângulo
    vert_map: Dict[Vec3, int] = {}
    verts: List[Vec3] = []
    faces: Set[Tuple[int,int,int]] = set()

    def add_vertex(v: Vec3) -> int:
        if v in vert_map: return vert_map[v]
        vert_map[v] = len(verts)+1
        verts.append(v)
        return vert_map[v]

    def canonical_face(a: int, b: int, c: int) -> Tuple[int,int,int]:
        # ordena para evitar duplicatas (ignora orientação)
        return tuple(sorted((a,b,c)))

    for t in tetras:
        vs = t.vertices()
        idxs = [add_vertex(vx) for vx in vs]
        # adicionar as 4 faces (remoção de duplicata automática)
        for (i,j,k) in FACES_TETRA:
            faces.add(canonical_face(idxs[i], idxs[j], idxs[k]))

    with open(path, "w", encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (malha unificada)\n")
        for v in verts:
            f.write(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
        for (a,b,c) in faces:
            f.write(f"f {a} {b} {c}\n")

# -----------------------------
# CLI
# -----------------------------
def build_argparser():
    p = argparse.ArgumentParser(description="Pirâmide Fractal — Tetraedro (Sierpinski)")
    p.add_argument("--nivel", type=int, default=2, help="Nível do fractal (0..N).")
    p.add_argument("--out", help="Salvar OBJ (por tetra). Ex.: sierpinski_n2.obj")
    p.add_argument("--out-mesh", help="Salvar OBJ (malha unificada). Ex.: sierpinski_mesh_n2.obj")
    return p

def main(argv=None) -> int:
    args = build_argparser().parse_args(argv)
    if args.nivel < 0:
        raise SystemExit("nivel deve ser >= 0")

    tetras = gerar_sierpinski_nivel(args.nivel)
    print(f"[OK] Gerados {len(tetras)} tetraedros (nível={args.nivel}).")

    if args.out:
        export_obj_por_tetra(tetras, args.out)
        print(f"[OK] OBJ (por tetra) salvo em: {args.out}")
    if args.out_mesh:
        export_obj_malha(tetras, args.out_mesh)
        print(f"[OK] OBJ (malha) salvo em: {args.out_mesh}")

    if not args.out and not args.out_mesh:
        # fallback: salva algo por padrão
        default = f"sierpinski_n{args.nivel}.obj"
        export_obj_por_tetra(tetras, default)
        print(f"[OK] OBJ (por tetra) salvo em: {default}")
    return 0

if __name__ == "__main__":
    import math
    raise SystemExit(main())
