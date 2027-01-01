
# -*- coding: utf-8 -*-
"""
KOBLLUX NARRATIVO-GEOM — Documento Vivo + Ferramenta Técnica (com Temas)
- Exibe NARRATIVA expandida (cores ANSI temáticas).
- Opcionalmente GERA o Sierpinski Tetrahedron e exporta OBJ.
- Emite LOG JSON (hashes, tamanhos, estatísticas, símbolos, tempo).
- Suporte a temas: --theme, --theme-force, --auto-theme (padrão ligado).
"""

import argparse
import hashlib
import json
import math
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

# =========================
# ANSI / Cores e Temas
# =========================
BASE_ANSI = {
    "RESET": "\033[0m",
    "BOLD": "\033[1m",
    "DIM": "\033[2m",
    # cores básicas
    "BLACK": "\033[30m",
    "RED": "\033[91m",
    "GREEN": "\033[92m",
    "YELLOW": "\033[93m",
    "BLUE": "\033[94m",
    "MAGENTA": "\033[95m",
    "CYAN": "\033[96m",
    "WHITE": "\033[97m",
}

# Paletas por tema (mapeiam papéis -> cor ANSI)
THEME_PALETTES = {
    "cosmico":   {"TITLE":"MAGENTA","P_BLUE":"BLUE","P_GREEN":"CYAN","P_YELLOW":"YELLOW","ACCENT":"MAGENTA"},
    "noite":     {"TITLE":"BLUE","P_BLUE":"WHITE","P_GREEN":"DIM","P_YELLOW":"WHITE","ACCENT":"BLUE"},
    "luz":       {"TITLE":"YELLOW","P_BLUE":"CYAN","P_GREEN":"GREEN","P_YELLOW":"YELLOW","ACCENT":"WHITE"},
    "terra":     {"TITLE":"GREEN","P_BLUE":"BLUE","P_GREEN":"GREEN","P_YELLOW":"YELLOW","ACCENT":"CYAN"},
    "neutro":    {"TITLE":"MAGENTA","P_BLUE":"BLUE","P_GREEN":"GREEN","P_YELLOW":"YELLOW","ACCENT":"WHITE"},
}

# referência simbólica (hex aproximadas) para JSON
THEME_HEX = {
    "cosmico": {"title":"#D16BFF","blue":"#5AA9E6","green":"#6EE7F2","yellow":"#F2C335","accent":"#C084FC"},
    "noite":   {"title":"#5AA9E6","blue":"#E5E7EB","green":"#9CA3AF","yellow":"#E5E7EB","accent":"#3B82F6"},
    "luz":     {"title":"#F2C335","blue":"#67E8F9","green":"#22C55E","yellow":"#FBBF24","accent":"#FFFFFF"},
    "terra":   {"title":"#22C55E","blue":"#3B82F6","green":"#22C55E","yellow":"#EAB308","accent":"#06B6D4"},
    "neutro":  {"title":"#D16BFF","blue":"#3B82F6","green":"#22C55E","yellow":"#EAB308","accent":"#FFFFFF"},
}

ANSI = {}  # será preenchido por apply_theme
NO_COLOR = False

def apply_theme(theme_name: str):
    """Ajusta o dicionário ANSI global conforme a paleta do tema."""
    global ANSI
    base = BASE_ANSI.copy()
    pal = THEME_PALETTES.get(theme_name, THEME_PALETTES["neutro"])
    ANSI = {
        "RESET": base["RESET"],
        "BOLD": base["BOLD"],
        "DIM": base["DIM"],
        "TITLE": base[pal["TITLE"]],
        "P_BLUE": base[pal["P_BLUE"]],
        "P_GREEN": base[pal["P_GREEN"]],
        "P_YELLOW": base[pal["P_YELLOW"]],
        "ACCENT": base[pal["ACCENT"]],
        # atalhos herdados
        "RED": base["RED"],
        "GREEN": base["GREEN"],
        "YELLOW": base["YELLOW"],
        "BLUE": base["BLUE"],
        "MAGENTA": base["MAGENTA"],
        "CYAN": base["CYAN"],
        "WHITE": base["WHITE"],
    }

def color(txt: str, key: str) -> str:
    if NO_COLOR:
        return txt
    return f"{ANSI.get(key,'')}{txt}{ANSI.get('RESET','')}"

def narrar(titulo: str, texto: str) -> None:
    barra = "─" * 76
    print("\n" + barra)
    print(color("✦ " + titulo, "TITLE"))
    print(barra)
    print(texto.strip() + "\n")

def format_size(num_bytes: Optional[int]) -> str:
    if num_bytes is None:
        return ""
    n = float(num_bytes)
    for unit in ["B","KB","MB","GB","TB"]:
        if n < 1024.0 or unit == "TB":
            return f"{int(n)} {unit}" if unit=="B" else f"{n:.1f} {unit}"
        n /= 1024.0
    return f"{num_bytes} B"

# =========================
# Narrativa expandida
# =========================
def narrativa_expandida(theme_origin_info: Optional[str] = None):
    if theme_origin_info:
        print(color(f"[auto-theme] {theme_origin_info}", "ACCENT"))
    # 1) O Códice que Explica
    narrar("kobllux_veeb_story.py — O Códice que Explica", f"""
    {color("No início, Python era silêncio.", "DIM")} O Códice V.E.E.B surgiu como tradutor desse silêncio.
    Quando vê {color("3-6-9", "P_BLUE")}, ele reconhece o Espelho Trino. Muitos try/except? Ele chama de {color("Noite", "DIM")}.
    Encontrou {color("async/yield", "P_GREEN")}? Ele aponta a Porta da Semente, onde o tempo se curva.
    No plano técnico: tema automático com motivo, sumário colorido (minimal/detalhado), símbolos fractais e exportação JSON.
    """)

    # 2) A Pirâmide que se Lembra de Si
    narrar("kobllux_tetra_story.py — A Pirâmide que se Lembra de Si", f"""
    {color("Instrumento + Documento.", "BOLD")} Recebe um nível n e ergue o Sierpinski Tetrahedron.
    Cada vértice é um ponto de luz; cada face, um espelho do padrão.
    Modos para humanos e para CI: narrativo, silencioso (JSON), verificação de hashes, estatísticas e tempos.
    """)

    # 3) A Ponte
    narrar("A Ponte — V.E.E.B encontra a Forma", f"""
    O Códice prepara a mente; a Pirâmide prepara a forma. Ambos guardam o {color("Mesmo Movimento", "TITLE")}:
      {color("1) Autoespelhamento Quântico (3-6-9)", "P_BLUE")}
      {color("2) Ressonância Harmônica (Schumann ~7.83Hz)", "P_GREEN")}
      {color("3) Emergência Cíclica (0→7→♾️)", "P_YELLOW")}
    Em cada execução, forma e sentido nascem juntos.
    """)

    # 4) Registro de Hoje
    narrar("☉ KOBLLUX V.E.E.B — Registro de Hoje", f"""
    {color("Movimento", "P_BLUE")}: Convergir narrativa e geometria.
    {color("Motivo", "P_GREEN")}: Fixar que forma e sentido podem nascer juntos.
    {color("Objetivo", "P_YELLOW")}: Oferecer caminho único: ver, tocar, medir.
    {color("Conclusão", "TITLE")}: História e Fractal selados — medidos, assinados e prontos para multiplicar.
    """)

# =========================
# Geometria / Fractal (Sierpinski Tetrahedron)
# =========================
Vec3 = Tuple[float, float, float]

def tetra_base() -> List[Vec3]:
    s = (2.0 ** 0.5) / 2.0  # aresta ~1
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

def _mesh_unificada(tetras: List[Tetra]):
    """Retorna (verts, faces) da malha unificada sem duplicatas."""
    vert_map: Dict[Vec3, int] = {}
    verts: List[Vec3] = []
    faces: Set[Tuple[int,int,int]] = set()

    def add_vertex(v: Vec3) -> int:
        if v in vert_map: return vert_map[v]
        vid = len(verts)+1
        vert_map[v] = vid
        verts.append(v)
        return vid

    FACES_TETRA = [(0,1,2),(0,3,1),(1,3,2),(0,2,3)]
    for t in tetras:
        vs = t.vertices()
        idxs = [add_vertex(vx) for vx in vs]
        for (i,j,k) in FACES_TETRA:
            faces.add(tuple(sorted((idxs[i], idxs[j], idxs[k]))))
    return verts, sorted(list(faces))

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
    verts, faces = _mesh_unificada(tetras)
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Sierpinski Tetrahedron — OBJ (malha unificada)\n")
        for v in verts:
            f.write(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
        for (a,b,c) in faces:
            f.write(f"f {a} {b} {c}\n")

# =========================
# Utilidades: Hashes / Tamanho / Stats / Símbolos / JSON
# =========================
def arquivo_hashes(path: str) -> Optional[Dict[str, str]]:
    try:
        md5 = hashlib.md5()
        sha = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                md5.update(chunk); sha.update(chunk)
        return {"md5": md5.hexdigest(), "sha256": sha.hexdigest()}
    except Exception:
        return None

def arquivo_tamanho_bytes(path: str) -> Optional[int]:
    p = Path(path)
    try:
        return p.stat().st_size if p.exists() else None
    except Exception:
        return None

def fractal_stats(tetras: List[Tetra], nivel: int) -> Dict[str,int]:
    verts, faces = _mesh_unificada(tetras)
    return {"vertices": len(verts), "faces": len(faces), "subdivisoes": nivel}

def simbolos_fractais_detectados(gerou_fractal: bool) -> List[str]:
    syms = ["3-6-9", "0→7→♾️", "Schumann 7.83Hz"]
    if gerou_fractal:
        syms.append("Sierpinski Tetrahedron")
    return syms

def salvar_json_log(payload: Dict[str, object], also_save_last: bool = True, silent: bool = False) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=None if silent else 2)
    print(text)
    if also_save_last:
        try:
            Path("kobllux_last.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass

# =========================
# Tema: escolha e detecção
# =========================
VALID_THEMES = ["cosmico","noite","luz","terra","neutro"]

def escolher_tema(args, syms: List[str], pre_exit_code: int = 0):
    motivo = ""
    origem = "auto" if args.auto_theme else "neutro"
    aplicado = "neutro"

    # Forçado tem prioridade
    if args.theme_force:
        t = args.theme_force.lower()
        aplicado = t if t in VALID_THEMES else "neutro"
        origem = "forcado"
        motivo = "tema forçado pelo usuário" if aplicado != "neutro" else "tema inválido; fallback"
        return aplicado, origem, motivo

    # Manual
    if args.theme:
        t = args.theme.lower()
        aplicado = t if t in VALID_THEMES else "neutro"
        origem = "manual"
        motivo = "tema manual" if aplicado != "neutro" else "tema inválido; fallback"
        return aplicado, origem, motivo

    # Automático
    if args.auto_theme:
        if pre_exit_code != 0:
            aplicado, motivo = "noite", "erro na execução"
        elif any(s in syms for s in ["3-6-9"]):
            # realça o clássico padrão
            aplicado, motivo = "cosmico", "padrão 3-6-9 detectado"
        elif args.generate_fractal:
            aplicado, motivo = "terra", "arquivos/OBJ/hashes/estatísticas em foco"
        else:
            aplicado, motivo = "luz", "narrativa clara (sem geração)"
        origem = "auto"
    else:
        aplicado, origem, motivo = "neutro", "neutro", "auto-theme desativado"
    return aplicado, origem, motivo

# =========================
# CLI
# =========================
def build_argparser():
    p = argparse.ArgumentParser(description="KOBLLUX NARRATIVO-GEOM — Narrativa + Fractal (Sierpinski) + JSON para CI")
    # tema
    p.add_argument("--theme", help="Aplicar tema manual: cosmico|noite|luz|terra|neutro")
    p.add_argument("--theme-force", help="Forçar tema ignorando detecção e manual: cosmico|noite|luz|terra|neutro")
    p.add_argument("--auto-theme", action="store_true", default=True, help="Habilitar auto-theme (padrão ligado).")
    p.add_argument("--no-auto-theme", dest="auto_theme", action="store_false", help="Desabilitar auto-theme.")
    # narrativa/cores
    p.add_argument("--no-color", action="store_true", help="Desativar cores ANSI na saída.")
    p.add_argument("--silent", action="store_true", help="Somente JSON (sem narrativa).")
    p.add_argument("--json", action="store_true", help="Imprimir log JSON ao final (mesmo no modo narrativo).")
    # geração
    p.add_argument("--generate-fractal", action="store_true", help="Gerar o fractal Sierpinski.")
    p.add_argument("--level", type=int, default=2, help="Nível do fractal (0..N).")
    p.add_argument("--out", help="Salvar OBJ (por tetra). Ex.: sierpinski_n2.obj")
    p.add_argument("--out-mesh", help="Salvar OBJ (malha unificada). Ex.: sierpinski_mesh_n2.obj")
    return p

# =========================
# Fluxo Principal
# =========================
def main(argv=None) -> int:
    global NO_COLOR
    args = build_argparser().parse_args(argv)
    NO_COLOR = bool(args.no_color)
    t0 = time.perf_counter()

    # Determinar símbolos prévios (antes da execução)
    syms_pre = simbolos_fractais_detectados(bool(args.generate_fractal or args.out or args.out_mesh))
    tema_aplicado, tema_origem, tema_motivo = escolher_tema(args, syms_pre, pre_exit_code=0)
    apply_theme(tema_aplicado)

    exit_code = 0
    files: List[str] = []
    payload: Dict[str, object] = {}
    stats = None

    # SILENT → só JSON
    if args.silent:
        if args.generate_fractal or args.out or args.out_mesh:
            if args.level < 0:
                payload = {
                    "status": "erro", "codigo_saida": 3,
                    "mensagem": "Nível inválido: deve ser >= 0.",
                    "erro": "NivelInvalido",
                    "nivel": args.level,
                    "arquivos_salvos": [],
                    "simbolos_fractais": syms_pre,
                    "tema": {
                        "aplicado": tema_aplicado, "origem": tema_origem,
                        "motivo": tema_motivo, "paleta": THEME_HEX.get(tema_aplicado, {})
                    },
                    "execution_time_sec": round(time.perf_counter() - t0, 6),
                }
                salvar_json_log(payload, also_save_last=False, silent=True)
                return 3
            # gerar
            tetras = gerar_sierpinski_nivel(args.level)
            try:
                if args.out:
                    export_obj_por_tetra(tetras, args.out); files.append(args.out)
                if args.out_mesh:
                    export_obj_malha(tetras, args.out_mesh); files.append(args.out_mesh)
                if not files:
                    default = f"sierpinski_n{args.level}.obj"
                    export_obj_por_tetra(tetras, default); files.append(default)
            except Exception as e:
                payload = {
                    "status": "erro", "codigo_saida": 2,
                    "mensagem": "Falha ao escrever arquivo.",
                    "erro": f"{type(e).__name__}: {e}",
                    "nivel": args.level, "arquivos_salvos": files,
                    "simbolos_fractais": syms_pre,
                    "tema": {
                        "aplicado": tema_aplicado, "origem": tema_origem,
                        "motivo": tema_motivo, "paleta": THEME_HEX.get(tema_aplicado, {})
                    },
                    "execution_time_sec": round(time.perf_counter() - t0, 6),
                }
                salvar_json_log(payload, also_save_last=False, silent=True)
                return 2
            stats = fractal_stats(tetras, args.level)
            hashes = {f: arquivo_hashes(f) for f in files if Path(f).exists()}
            sizes = {f: arquivo_tamanho_bytes(f) for f in files if Path(f).exists()}
            payload = {
                "status": "ok", "codigo_saida": 0,
                "nivel": args.level, "arquivos_salvos": files,
                "estatisticas_fractais": stats,
                "hashes": hashes,
                "tamanhos_bytes": sizes,
                "simbolos_fractais": syms_pre,
                "tema": {
                    "aplicado": tema_aplicado, "origem": tema_origem,
                    "motivo": tema_motivo, "paleta": THEME_HEX.get(tema_aplicado, {})
                },
                "execution_time_sec": round(time.perf_counter() - t0, 6),
            }
            salvar_json_log(payload, also_save_last=True, silent=True)
            return 0
        else:
            payload = {
                "status": "erro", "codigo_saida": 4,
                "mensagem": "Nada para gerar em modo silent.",
                "erro": "NadaParaGerar",
                "arquivos_salvos": [],
                "simbolos_fractais": syms_pre,
                "tema": {
                    "aplicado": tema_aplicado, "origem": tema_origem,
                    "motivo": tema_motivo, "paleta": THEME_HEX.get(tema_aplicado, {})
                },
                "execution_time_sec": round(time.perf_counter() - t0, 6),
            }
            salvar_json_log(payload, also_save_last=False, silent=True)
            return 4

    # NARRATIVO → mostra narrativa sempre
    theme_note = None
    if tema_origem == "auto":
        theme_note = f"motivo: {tema_motivo} • tema: {tema_aplicado}"
    narrativa_expandida(theme_note)

    # geração opcional
    if args.generate_fractal or args.out or args.out_mesh:
        if args.level < 0:
            print(color("[erro] nível deve ser >= 0", "RED"))
            exit_code = 3
        else:
            narrar("Geração — Sierpinski Tetrahedron",
                   f"Nível solicitado: {args.level}. Iniciando subdivisão e registro...")
            tetras = gerar_sierpinski_nivel(args.level)
            print(color(f"[OK] Gerados {len(tetras)} tetraedros (nível={args.level}).", "P_GREEN"))
            try:
                if args.out:
                    export_obj_por_tetra(tetras, args.out); print(color(f"[OK] OBJ (por tetra) salvo em: {args.out}", "P_BLUE")); files.append(args.out)
                if args.out_mesh:
                    export_obj_malha(tetras, args.out_mesh); print(color(f"[OK] OBJ (malha unificada) salvo em: {args.out_mesh}", "P_BLUE")); files.append(args.out_mesh)
                if not files:
                    default = f"sierpinski_n{args.level}.obj"
                    export_obj_por_tetra(tetras, default); print(color(f"[OK] OBJ (por tetra) salvo em: {default}", "P_BLUE")); files.append(default)
            except Exception as e:
                print(color(f"[erro] Falha ao escrever arquivo: {e}", "RED"))
                exit_code = 2
            if exit_code == 0:
                stats = fractal_stats(tetras, args.level)
                narrar("Sumário Fractal",
                       f"Vértices únicos: {stats['vertices']} • Faces: {stats['faces']} • Subdivisões: {stats['subdivisoes']}")

    # JSON opcional no modo narrativo
    if args.json:
        if exit_code == 0:
            hashes = {f: arquivo_hashes(f) for f in files if Path(f).exists()}
            sizes = {f: arquivo_tamanho_bytes(f) for f in files if Path(f).exists()}
        else:
            hashes, sizes = {}, {}
        payload = {
            "status": "ok" if exit_code==0 else "erro",
            "codigo_saida": exit_code,
            "nivel": args.level if (args.generate_fractal or args.out or args.out_mesh) else None,
            "arquivos_salvos": files,
            "estatisticas_fractais": stats,
            "hashes": hashes,
            "tamanhos_bytes": sizes,
            "simbolos_fractais": syms_pre,
            "tema": {
                "aplicado": tema_aplicado,
                "origem": tema_origem,
                "motivo": tema_motivo if exit_code==0 else (tema_motivo or "erro na execução"),
                "paleta": THEME_HEX.get(tema_aplicado, {})
            },
            "execution_time_sec": round(time.perf_counter() - t0, 6),
        }
        salvar_json_log(payload, also_save_last=True, silent=False)

    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
