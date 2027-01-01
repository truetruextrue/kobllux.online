
# -*- coding: utf-8 -*-
"""
KOBLLUX TETRA STORY — Instrumento Geométrico + Documento Narrativo
Inclui: narrativa com cores ANSI, gerador Sierpinski Tetrahedron, logs JSON para CI,
hashes MD5/SHA256, verificações de integridade e auditoria em lote.
"""

import argparse
import json
import math
import sys
from dataclasses import dataclass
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
    barra = "─" * 76
    print("\n" + barra)
    print(color("✦ " + titulo, "TITLE"))
    print(barra)
    print(texto.strip() + "\n")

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
    p.add_argument("--strict", action="store_true", help="Em --verify-all, trata AUSENTES como falha (código 5) mas conta separado.")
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
            results = []
            exit_code = 0
            ok_count = 0
            div_count = 0
            aus_count = 0
            for fname, hobj in hashes_ref.items():
                local = arquivo_hashes(fname)
                if local is None:
                    aus_count += 1
                    code_item = 5 if args.strict else 6
                    results.append({"arquivo": fname, "status": "ausente", "codigo": code_item})
                    if args.strict:
                        if exit_code != 5: exit_code = 5
                    else:
                        exit_code = 6 if exit_code == 0 else exit_code
                    if not args.silent:
                        print(color(f"❌ ausente: {fname}" if args.strict else f"⚠ arquivo ausente: {fname}", "YELLOW" if not args.strict else "RED"))
                    continue
                ok = (local.get("md5")==hobj.get("md5")) and (local.get("sha256")==hobj.get("sha256"))
                if ok:
                    ok_count += 1
                    results.append({"arquivo": fname, "status": "ok", "codigo": 0})
                    if not args.silent:
                        print(color(f"✅ verificado: {fname}", "GREEN"))
                else:
                    div_count += 1
                    results.append({"arquivo": fname, "status": "divergente", "codigo": 5})
                    if exit_code == 0: exit_code = 5
                    if not args.silent:
                        print(color(f"❌ divergente: {fname}", "RED"))
            # Resumo
            titulo = "Resumo verificação (STRICT)" if args.strict else "Resumo verificação em lote"
            if not args.silent:
                narrar(titulo, f"{ok_count} ok • {div_count} divergentes • {aus_count} ausentes")
            if args.silent or args.json:
                payload = {
                    "status": "ok" if exit_code==0 else "erro",
                    "codigo_saida": exit_code,
                    "json_ref": ref_path,
                    "contagem": {"ok": ok_count, "divergentes": div_count, "ausentes": aus_count},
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
        local = arquivo_hashes(fname)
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
            print(color(f"✅ Hash verificado: {fname}", "GREEN") if ok else color(f"❌ Hash divergente: {fname}", "RED"))
        if args.silent or args.json:
            payload = {
                "status": "ok" if ok else "erro",
                "codigo_saida": 0 if ok else 5,
                "arquivo": fname, "json_ref": ref_path,
                "hash_local": local, "hash_ref": hashes_ref[fname]
            }
            salvar_json_log(payload, also_save_last=False, silent=args.silent)
        return 0 if ok else 5

    # ================= Narrativa / Geração =================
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
