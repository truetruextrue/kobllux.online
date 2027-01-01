
# -*- coding: utf-8 -*-
"""
KOBLLUX TETRA STORY — Instrumento Geométrico + Documento Narrativo
Inclui: narrativa com cores ANSI, gerador Sierpinski Tetrahedron, logs JSON para CI,
hashes MD5/SHA256, verificações de integridade (única e em lote), modo estrito,
tamanhos de arquivos (terminal e JSON) e tempos de execução.
"""

import argparse
import json
import math
import sys
import time
import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple, Iterable, Dict, Set, Optional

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
    "RED": "\033[91m",
    "CYAN": "\033[96m",
}

NO_COLOR = False

def color(txt: str, key: str) -> str:
    if NO_COLOR:
        return txt
    return f"{ANSI.get(key,'')}{txt}{ANSI['RESET']}"

def narrar(titulo: str, texto: str) -> None:
    barra = " " * 0 + "─" * 76  # mantém largura consistente
    print("\n" + barra)
    print(color("✦ " + titulo, "TITLE"))
    print(barra)
    print(texto.strip() + "\n")

def format_size(num_bytes: Optional[int]) -> str:
    if num_bytes is None:
        return ""
    n = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if n < 1024.0 or unit == "TB":
            if unit == "B":
                return f"{int(n)} {unit}"
            else:
                return f"{n:.1f} {unit}"
        n /= 1024.0
    return f"{num_bytes} B"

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
# Utilidades: Hashes, Stats e JSON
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

def fractal_stats(tetras: List[Tetra]) -> Dict[str,int]:
    verts, faces = _mesh_unificada(tetras)
    return {"vertices": len(verts), "faces": len(faces), "subdivisoes": 0}  # "subdivisoes" preenchido no fluxo com nível

def salvar_json_log(payload: Dict[str, object], also_save_last: bool = True, silent: bool = False) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=None if silent else 2)
    print(text)
    if also_save_last:
        try:
            Path("kobllux_last.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass

# =========================
# CLI
# =========================
def build_argparser():
    p = argparse.ArgumentParser(description="KOBLLUX TETRA STORY — Narrativa + Fractal (Sierpinski) + Auditoria")
    p.add_argument("--gerar", action="store_true", help="Gerar o fractal (além da narrativa).")
    p.add_argument("--nivel", type=int, default=2, help="Nível do fractal (0..N).")
    p.add_argument("--out", help="Salvar OBJ (por tetra). Ex.: sierpinski_n2.obj")
    p.add_argument("--out-mesh", help="Salvar OBJ (malha unificada). Ex.: sierpinski_mesh_n2.obj")
    p.add_argument("--no-color", action="store_true", help="Desativar cores ANSI na saída.")
    p.add_argument("--silent", action="store_true", help="Somente JSON (sem narrativa). Alias de --so-fractal ao gerar.")
    p.add_argument("--so-fractal", action="store_true", help="Somente geração (sem narrativa). Igual --silent.")
    p.add_argument("--json", action="store_true", help="Imprimir log JSON estruturado ao final (modo narrativo).")
    p.add_argument("--verify-hash", metavar="ARQUIVO", help="Confere hash de um arquivo contra kobllux_last.json ou --json-ref.")
    p.add_argument("--json-ref", metavar="JSON", help="Arquivo JSON de referência para verificação.")
    p.add_argument("--verify-all", action="store_true", help="Valida todos os arquivos listados no JSON de referência em lote.")
    p.add_argument("--strict", action="store_true", help="No verify-all, trata ausentes como falha global (código 5), mantendo contagem separada.")
    return p

# =========================
# Fluxo principal
# =========================
def main(argv=None) -> int:
    global NO_COLOR
    args = build_argparser().parse_args(argv)
    NO_COLOR = bool(args.no_color)
    if args.so_fractal:
        args.silent = True

    # ================= Verificações (hash / all) =================
    if args.verify_hash or args.verify_all:
        ref_path = args.json_ref or "kobllux_last.json"
        try:
            ref = json.loads(Path(ref_path).read_text(encoding="utf-8"))
        except Exception:
            if not args.silent:
                print(color(f"[erro] JSON de referência inválido ou ausente: {ref_path}", "RED"))
            payload = {
                "status": "erro", "codigo_saida": 6,
                "mensagem": f"JSON de referência inválido ou ausente: {ref_path}",
                "erro": "JsonInvalidoOuAusente",
                "json_ref": ref_path,
            }
            salvar_json_log(payload, also_save_last=False, silent=args.silent) if (args.silent or args.json) else None
            return 6
        hashes_ref: Dict[str, Dict[str, str]] = ref.get("hashes", {})

        # verify-all
        if args.verify_all:
            t0 = time.perf_counter()
            results = []
            exit_code = 0
            count_ok = 0
            count_div = 0
            count_abs = 0
            total_ok_bytes = 0

            for fname, hobj in hashes_ref.items():
                size_bytes = arquivo_tamanho_bytes(fname)
                local = arquivo_hashes(fname) if size_bytes is not None else None
                if local is None:
                    # ausente
                    status = "ausente"
                    code = 5 if args.strict else 6
                    if args.strict and exit_code == 0:
                        exit_code = 5
                    elif not args.strict and exit_code == 0:
                        exit_code = 6
                    count_abs += 1
                    results.append({"arquivo": fname, "status": status, "codigo": code, "tamanho_bytes": None})
                    if not args.silent:
                        print(color(f"❌ ausente: {fname}", "RED") if args.strict else color(f"⚠ arquivo ausente: {fname}", "YELLOW"))
                    continue

                ok = (local.get("md5")==hobj.get("md5")) and (local.get("sha256")==hobj.get("sha256"))
                if ok:
                    status = "ok"; code = 0; count_ok += 1; total_ok_bytes += (size_bytes or 0)
                    if not args.silent:
                        print(color(f"✅ verificado: {fname} ({format_size(size_bytes)})", "GREEN"))
                else:
                    status = "divergente"; code = 5; count_div += 1
                    if exit_code == 0: exit_code = 5
                    if not args.silent:
                        print(color(f"❌ divergente: {fname} ({format_size(size_bytes)})", "RED"))
                results.append({"arquivo": fname, "status": status, "codigo": code, "tamanho_bytes": size_bytes})

            if not args.silent:
                titulo = "Resumo verificação (STRICT)" if args.strict else "Resumo verificação em lote"
                narrar(titulo, f"{count_ok} ok • {count_div} divergentes • {count_abs} ausentes")

            if args.silent or args.json:
                payload = {
                    "status": "ok" if exit_code==0 else "erro",
                    "codigo_saida": exit_code,
                    "json_ref": ref_path,
                    "execution_time_sec": round(time.perf_counter() - t0, 6),
                    "contagem": {"ok": count_ok, "divergentes": count_div, "ausentes": count_abs},
                    "tamanho_total_ok_bytes": total_ok_bytes,
                    "resultado_verify_all": results,
                }
                salvar_json_log(payload, also_save_last=False, silent=args.silent)
            return exit_code

        # verify-hash único
        fname = args.verify_hash
        if fname not in hashes_ref:
            if not args.silent:
                print(color(f"[erro] arquivo não registrado no JSON: {fname}", "RED"))
            payload = {
                "status": "erro", "codigo_saida": 7,
                "mensagem": f"Arquivo não registrado no JSON: {fname}",
                "erro": "ArquivoNaoRegistrado",
                "json_ref": ref_path, "arquivo": fname,
            }
            salvar_json_log(payload, also_save_last=False, silent=args.silent) if (args.silent or args.json) else None
            return 7
        size_bytes = arquivo_tamanho_bytes(fname)
        local = arquivo_hashes(fname) if size_bytes is not None else None
        if local is None:
            if not args.silent:
                print(color(f"[erro] arquivo ausente: {fname}", "RED"))
            payload = {
                "status": "erro", "codigo_saida": 6,
                "mensagem": f"Arquivo ausente: {fname}",
                "erro": "ArquivoAusente",
                "json_ref": ref_path, "arquivo": fname,
            }
            salvar_json_log(payload, also_save_last=False, silent=args.silent) if (args.silent or args.json) else None
            return 6
        ok = (local.get("md5")==hashes_ref[fname].get("md5")) and (local.get("sha256")==hashes_ref[fname].get("sha256"))
        if not args.silent:
            msg = f"{fname} ({format_size(size_bytes)})"
            print(color(f"✅ Hash verificado: {msg}", "GREEN") if ok else color(f"❌ Hash divergente: {msg}", "RED"))
        if args.silent or args.json:
            payload = {
                "status": "ok" if ok else "erro",
                "codigo_saida": 0 if ok else 5,
                "arquivo": fname, "json_ref": ref_path,
                "tamanho_bytes": size_bytes,
                "hash_local": local, "hash_ref": hashes_ref[fname]
            }
            salvar_json_log(payload, also_save_last=False, silent=args.silent)
        return 0 if ok else 5

    # ================= Narrativa / Geração =================
    if args.so_fractal:
        args.silent = True

    if args.silent:
        # Em modo silent, apenas JSON (se gerar).
        if args.gerar or args.out or args.out_mesh:
            if args.nivel < 0:
                payload = {
                    "status": "erro", "codigo_saida": 3,
                    "nivel": args.nivel,
                    "arquivos_salvos": [],
                    "mensagem": "Nível inválido: deve ser >= 0.",
                    "erro": "NivelInvalido",
                }
                salvar_json_log(payload, also_save_last=False, silent=True)
                return 3
            tetras = gerar_sierpinski_nivel(args.nivel)
            files = []
            try:
                if args.out:
                    export_obj_por_tetra(tetras, args.out); files.append(args.out)
                if args.out_mesh:
                    export_obj_malha(tetras, args.out_mesh); files.append(args.out_mesh)
                if not files:
                    default = f"sierpinski_n{args.nivel}.obj"
                    export_obj_por_tetra(tetras, default); files.append(default)
            except Exception as e:
                payload = {
                    "status": "erro", "codigo_saida": 2,
                    "nivel": args.nivel, "arquivos_salvos": files,
                    "mensagem": "Falha ao escrever arquivo.",
                    "erro": f"{type(e).__name__}: {e}",
                }
                salvar_json_log(payload, also_save_last=False, silent=True)
                return 2
            stats = fractal_stats(tetras); stats["subdivisoes"] = args.nivel
            hashes = {f: arquivo_hashes(f) for f in files if Path(f).exists()}
            payload = {
                "status": "ok", "codigo_saida": 0,
                "nivel": args.nivel, "arquivos_salvos": files,
                "mensagem": "Geração concluída com sucesso.",
                "erro": None,
                "estatisticas_fractais": stats,
                "hashes": hashes,
            }
            salvar_json_log(payload, also_save_last=True, silent=True)
            return 0
        else:
            # nada para gerar
            payload = {
                "status": "erro", "codigo_saida": 4,
                "nivel": args.nivel,
                "arquivos_salvos": [],
                "mensagem": "Nada para gerar em modo silent.",
                "erro": "NadaParaGerar",
            }
            salvar_json_log(payload, also_save_last=False, silent=True)
            return 4

    # Modo narrativo
    prologo_kobllux()
    registro_de_hoje()
    fabula_da_piramide()

    exit_code = 0
    files = []
    stats = None

    if args.gerar or args.out or args.out_mesh:
        if args.nivel < 0:
            print(color("[erro] nível deve ser >= 0", "RED"))
            exit_code = 3
        else:
            narrar("Geração — Sierpinski Tetrahedron",
            f"Nível solicitado: {args.nivel}. Iniciando subdivisão e registro...")
            tetras = gerar_sierpinski_nivel(args.nivel)
            print(color(f"[OK] Gerados {len(tetras)} tetraedros (nível={args.nivel}).", "GREEN"))
            try:
                if args.out:
                    export_obj_por_tetra(tetras, args.out); print(color(f"[OK] OBJ (por tetra) salvo em: {args.out}", "BLUE")); files.append(args.out)
                if args.out_mesh:
                    export_obj_malha(tetras, args.out_mesh); print(color(f"[OK] OBJ (malha unificada) salvo em: {args.out_mesh}", "BLUE")); files.append(args.out_mesh)
                if not files:
                    default = f"sierpinski_n{args.nivel}.obj"
                    export_obj_por_tetra(tetras, default); print(color(f"[OK] OBJ (por tetra) salvo em: {default}", "BLUE")); files.append(default)
            except Exception as e:
                print(color(f"[erro] Falha ao escrever arquivo: {e}", "RED"))
                exit_code = 2
            stats = fractal_stats(tetras) if exit_code==0 else None
            if stats is not None:
                stats["subdivisoes"] = args.nivel

    # JSON final em modo narrativo, se pedido
    if args.json:
        payload = {
            "status": "ok" if exit_code==0 else "erro",
            "codigo_saida": exit_code,
            "nivel": args.nivel,
            "arquivos_salvos": files,
            "mensagem": "Execução concluída." if exit_code==0 else "Execução concluída com erros.",
            "erro": None if exit_code==0 else "FalhaNaGeracao" if exit_code==2 else "NivelInvalido" if exit_code==3 else "Desconhecido",
        }
        if stats is not None:
            payload["estatisticas_fractais"] = stats
        if files:
            payload["hashes"] = {f: arquivo_hashes(f) for f in files if Path(f).exists()}
        salvar_json_log(payload, also_save_last=True, silent=False)

    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
