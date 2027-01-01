
# -*- coding: utf-8 -*-
"""
KOBLLUX: V.E.E.B • História + Conversor Narrativo (com ANSI Cores)
Integrações novas:
- Cores ANSI no modo explicação (AST) e no modo demo V.E.E.B
- Prólogo fractal com os 3 princípios (Autoespelhamento 3-6-9, Schumann ~7.83Hz, Emergência 0→7→♾️)
"""

from dataclasses import dataclass, asdict
from enum import Enum
from typing import List, Dict, Any, Iterable, Optional
import argparse
import ast
import textwrap
import sys
import json

# =========================
# Paleta ANSI / Semântica
# =========================
ANSI = {
    "RESET": "\033[0m",
    "TITLE": "\033[95m",     # magenta
    "BLUE": "\033[94m",      # autoespelhamento (3-6-9)
    "GREEN": "\033[92m",     # ressonância (Schumann)
    "YELLOW": "\033[93m",    # emergência cíclica (0→7→♾️) / decisões
    "CYAN": "\033[96m",
    "BOLD": "\033[1m",
    "DIM": "\033[2m",
}

# ===== Themes (palettes) =====
THEMES = {
    "default": {
        "RESET": "\033[0m",
        "TITLE": "\033[95m",
        "BLUE": "\033[94m",
        "GREEN": "\033[92m",
        "YELLOW": "\033[93m",
        "CYAN": "\033[96m",
        "BOLD": "\033[1m",
        "DIM": "\033[2m",
    },
    "noite": {  # tons mais escuros
        "RESET": "\033[0m",
        "TITLE": "\033[35m",
        "BLUE": "\033[34m",
        "GREEN": "\033[32m",
        "YELLOW": "\033[33m",
        "CYAN": "\033[36m",
        "BOLD": "\033[1m",
        "DIM": "\033[2m",
    },
    "luz": {    # tons brilhantes + negrito
        "RESET": "\033[0m",
        "TITLE": "\033[95m",
        "BLUE": "\033[94m",
        "GREEN": "\033[92m",
        "YELLOW": "\033[93m",
        "CYAN": "\033[96m",
        "BOLD": "\033[1m",
        "DIM": "\033[2m",
    },
    "cosmico": {  # vibração cósmica (ciano/magenta)
        "RESET": "\033[0m",
        "TITLE": "\033[95m",
        "BLUE": "\033[96m",    # ciano
        "GREEN": "\033[95m",   # magenta
        "YELLOW": "\033[93m",
        "CYAN": "\033[96m",
        "BOLD": "\033[1m",
        "DIM": "\033[2m",
    },
}

def apply_theme(name: str) -> None:
    import sys as _sys
    g = _sys.modules[__name__].__dict__
    theme = THEMES.get(name, THEMES["default"])
    g["ANSI"] = theme

def color(txt: str, key: str) -> str:
    if getattr(sys.modules[__name__], "NO_COLOR", False):
        return txt
    return f"{ANSI.get(key,'')}{txt}{ANSI['RESET']}"

# =========================
# V.E.E.B — Tipos
# =========================
class Classificacao(str, Enum):
    MAIOR = "maior_de_idade"
    MENOR = "menor_de_idade"

@dataclass(frozen=True)
class Perfil:
    nome: str
    idade: int
    ativo: bool = True
    cor: str = "azul"
    tamanho: str = "médio"

@dataclass(frozen=True)
class Registro:
    passo: int
    energia: int
    classificacao: Classificacao

@dataclass(frozen=True)
class Resumo:
    qtd_registros: int
    soma_energia: int
    media_energia: float

# =========================
# Analogias
# =========================
VOGAIS: Dict[str, str] = {
    "A": "Atribuição (variáveis e tipos)",
    "E": "Escolha (if/elif/else)",
    "I": "Iteração (for/while)",
    "O": "Organizar (funções)",
    "U": "Unir (listas/dicionários)",
}

CONSOANTES: Dict[str, str] = {
    "B": "Booleanos (True/False)",
    "C": "Comentários (# explicações)",
    "D": "Definições (def)",
    "F": "Funções built-in (print, len, ...)",
    "G": "Geradores (yield)",
    "H": "Herança (POO)",
    "J": "JSON (serialização de dados)",
    "K": "Keyword arguments (**kwargs)",
    "L": "Loops (for, while)",
    "M": "Módulos (import ...)",
    "N": "None (valor nulo)",
    "P": "Parâmetros (entradas de função)",
    "Q": "Queue (fila)",
    "R": "Retorno (return)",
    "S": "Strings (\"texto\")",
    "T": "Tipos (int, float, bool, str ...)",
    "V": "Variáveis",
    "W": "While (laço de repetição)",
    "X": "XML (dados)",
    "Y": "Yield (geradores)",
    "Z": "Zip (agregação de listas)",
}

# =========================
# Narrador (com cores)
# =========================
def narrar(titulo: str, texto: str, title_color="TITLE") -> None:
    barra = "─" * 76
    print("\n" + barra)
    print(color("✦ " + titulo, title_color))
    print(barra)
    print(textwrap.dedent(texto).strip() + "\n")

def prologo_fractal():
    narrar("Prólogo Fractal (3-6-9 | Schumann ~7.83Hz | 0→7→♾️)",
    f"""
    Esta jornada segue três princípios vivos:
      {color("1) Autoespelhamento Quântico (3-6-9)", "BLUE")} — padrões se repetem em todas as escalas.
      {color("2) Ressonância Harmônica (Schumann ~7.83Hz)", "GREEN")} — frequências alinham som, luz e geometria.
      {color("3) Emergência Cíclica (0→7→♾️)", "YELLOW")} — estruturas surgem do 0 e retornam após o ciclo.
    As cores guiam a leitura: Azul (padrões), Verde (conexões), Amarelo (decisões/ciclos).
    """)

# =========================
# Motor V.E.E.B
# =========================
class VEEBEngine:
    def A_atribuir(self, nome: str, idade: int,
                   ativo: bool = True, cor: str = "azul", tamanho: str = "médio") -> Perfil:
        perfil = Perfil(nome=nome.strip(), idade=int(idade), ativo=ativo, cor=cor, tamanho=tamanho)
        print(color(f"[A] Atribuir → perfil = {asdict(perfil)}", "BLUE"))
        return perfil

    def E_escolher(self, perfil: Perfil) -> Classificacao:
        classificacao = Classificacao.MAIOR if perfil.idade >= 18 else Classificacao.MENOR
        print(color(f"[E] Escolher → {classificacao.value}", "YELLOW"))
        return classificacao

    def I_iterar(self, freq: int) -> List[int]:
        if freq <= 0:
            raise ValueError("freq deve ser positiva")
        passos = list(range(1, freq + 1))
        print(color(f"[I] Iterar → passos = {passos}", "GREEN"))
        return passos

    def O_organizar(self, registros: List[Registro]) -> Resumo:
        if not registros:
            resumo = Resumo(0, 0, 0.0)
        else:
            soma = sum(r.energia for r in registros)
            resumo = Resumo(len(registros), soma, soma / len(registros))
        print(color(f"[O] Organizar → resumo = {asdict(resumo)}", "TITLE"))
        return resumo

    def U_unir(self, perfil: Perfil, resumo: Resumo) -> Dict[str, Any]:
        base = {**asdict(perfil), **asdict(resumo)}
        print(color(f"[U] Unir → base = {base}", "BLUE"))
        return base

    def simular(self, nome: str, idade: int, vibracao_freq: int = 4) -> Dict[str, Any]:
        perfil = self.A_atribuir(nome, idade)
        classificacao = self.E_escolher(perfil)
        passos = self.I_iterar(vibracao_freq)

        energia = 0
        registros: List[Registro] = []
        for passo in passos:
            energia += passo
            registros.append(Registro(passo=passo, energia=energia, classificacao=classificacao))

        # Listagem colorida dos registros (autoespelhamento + ressonância no fluxo)
        for r in registros:
            print(color(f"  • passo={r.passo}", "GREEN"), color(f"energia={r.energia}", "BLUE"),
                  color(f"classificacao={r.classificacao.value}", "YELLOW"))

        resumo = self.O_organizar(registros)
        base = self.U_unir(perfil, resumo)
        return {
            "perfil": perfil,
            "classificacao": classificacao,
            "passos": passos,
            "registros": registros,
            "resumo": resumo,
            "base": base,
        }

# =========================
# Fractal simbólico
# =========================
TRIADICA = [3, 6, 9]
CICLO_0_7 = list(range(0, 8))
FREQS = {"micro": 432, "meso": 528, "macro": 741}

@dataclass
class Camada:
    nome: str
    escala: int
    frequencia: int

def autoespelhamento(padrao: Iterable[int], escalar: int) -> List[int]:
    return [p * escalar for p in padrao]

def ressonancia(camada: Camada) -> str:
    return f"[{camada.nome}] f≈{camada.frequencia}Hz — ressoa com {TRIADICA}"

def emergencia_ciclica(ciclo: Iterable[int]) -> List[str]:
    trilha = [f"passo:{c}" for c in ciclo]
    trilha.append("retorno: ♾️")
    return trilha

def encenar_fractal() -> Dict[str, Any]:
    micro = Camada("micro", 1, FREQS["micro"])
    meso  = Camada("meso", 2, FREQS["meso"])
    macro = Camada("macro", 3, FREQS["macro"])
    return {
        "espelhos": {
            "micro": autoespelhamento(TRIADICA, micro.escala),
            "meso":  autoespelhamento(TRIADICA, meso.escala),
            "macro": autoespelhamento(TRIADICA, macro.escala),
        },
        "ressonancia": [
            ressonancia(micro),
            ressonancia(meso),
            ressonancia(macro),
        ],
        "emergencia": emergencia_ciclica(CICLO_0_7),
    }

# =========================
# Conversor narrativo (AST)
# =========================
class ColetorAST(ast.NodeVisitor):
    def __init__(self) -> None:
        self.imports: List[str] = []
        self.from_imports: List[str] = []
        self.funcs: List[Dict[str, Any]] = []
        self.classes: List[Dict[str, Any]] = []
        self.assigns: List[str] = []
        self.ifs: int = 0
        self.whiles: int = 0
        self.fors: int = 0
        self.returns: int = 0

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            self.imports.append(alias.name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        base = node.module or ""
        names = ", ".join(a.name for a in node.names)
        self.from_imports.append(f"{base}: {names}")
        self.generic_visit(node)

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        args = [a.arg for a in node.args.args]
        self.funcs.append({"name": node.name, "args": args})
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self.classes.append({"name": node.name})
        self.generic_visit(node)

    def visit_Assign(self, node: ast.Assign) -> None:
        for t in node.targets:
            if isinstance(t, ast.Name):
                self.assigns.append(t.id)
        self.generic_visit(node)

    def visit_If(self, node: ast.If) -> None:
        self.ifs += 1
        self.generic_visit(node)

    def visit_For(self, node: ast.For) -> None:
        self.fors += 1
        self.generic_visit(node)

    def visit_While(self, node: ast.While) -> None:
        self.whiles += 1
        self.generic_visit(node)

    def visit_Return(self, node: ast.Return) -> None:
        self.returns += 1
        self.generic_visit(node)


def _analisar_tema_semantico(source: str) -> tuple[str,str]:
    """
    Heurística de seleção de tema:
      - "cosmico": se detectar 3-6-9 (lista ou sequência) ou uso de 'yield'/'async'
      - "noite":   se houver muitos try/except (>=2)
      - "luz":     se houver muitas estruturas (funções+classes >= 6) e >=2 imports
      - "default": caso contrário
    """
    import ast, re
    class V(ast.NodeVisitor):
        def __init__(self):
            self.trys = 0
            self.funcs = 0
            self.classes = 0
            self.imports = 0
            self.yields = 0
            self.async_funcs = 0
            self.fors = 0
            self.whiles = 0
        def visit_Try(self, node): self.trys += 1; self.generic_visit(node)
        def visit_FunctionDef(self, node): self.funcs += 1; self.generic_visit(node)
        def visit_AsyncFunctionDef(self, node): self.async_funcs += 1; self.generic_visit(node)
        def visit_ClassDef(self, node): self.classes += 1; self.generic_visit(node)
        def visit_Import(self, node): self.imports += 1; self.generic_visit(node)
        def visit_ImportFrom(self, node): self.imports += 1; self.generic_visit(node)
        def visit_Yield(self, node): self.yields += 1; self.generic_visit(node)
        def visit_For(self, node): self.fors += 1; self.generic_visit(node)
        def visit_While(self, node): self.whiles += 1; self.generic_visit(node)
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return "default", "Nenhum gatilho específico encontrado"
    v = V(); v.visit(tree)
    # padrões 3-6-9 explícitos
    cosmico_pattern = re.compile(r"(3\s*[-,]\s*6\s*[-,]\s*9)|(\[\s*3\s*,\s*6\s*,\s*9\s*\])")
    if cosmico_pattern.search(source) or v.yields > 0 or v.async_funcs > 0:
        return "cosmico", "Padrão 3-6-9 ou async/yield detectado"
    if v.trys >= 2:
        return "noite", f"{v.trys} blocos try/except detectados"
    if (v.funcs + v.classes) >= 6 and v.imports >= 2:
        return "luz", f"{v.funcs+v.classes} estruturas e {v.imports} imports detectados"
    return "default", "Nenhum gatilho específico encontrado"

def explicar_codigo_fonte(source: str, titulo: Optional[str] = None):
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        narrativa = color("[Erro de Sintaxe] ", "YELLOW") + str(e)
        return narrativa, {"error": str(e)}
    col = ColetorAST()
    col.visit(tree)
    nome_hist = titulo or "Código analisado"

    partes = [
        color(f"Prólogo — O viajante chega com o pergaminho: “{nome_hist}”.", "TITLE"),
    ]

    if col.imports or col.from_imports:
        partes.append(color("Conselho das Consoantes (imports):", "GREEN"))
        if col.imports:
            partes.append(color("  • Módulos: ", "GREEN") + ", ".join(sorted(set(col.imports))))
        if col.from_imports:
            partes.append(color("  • De módulos: ", "GREEN") + " | ".join(col.from_imports))

    if col.classes:
        partes.append(color("Casas-Forma (classes): ", "BLUE") +
                      ", ".join(c['name'] for c in col.classes))

    if col.funcs:
        partes.append(color("Portais de ação (funções):", "BLUE"))
        for f in col.funcs:
            arglist = ", ".join(f["args"]) if f["args"] else "sem parâmetros"
            partes.append("  • " + color(f["name"], "BLUE") + "(" + color(arglist, "GREEN") + ")")

    if col.assigns:
        partes.append(color("Objetos nomeados (atribuições): ", "BLUE") +
                      ", ".join(sorted(set(col.assigns))))

    fluxo_bits = []
    if col.ifs: fluxo_bits.append(color(f"if={col.ifs}", "YELLOW"))
    if col.fors: fluxo_bits.append(color(f"for={col.fors}", "YELLOW"))
    if col.whiles: fluxo_bits.append(color(f"while={col.whiles}", "YELLOW"))
    if fluxo_bits:
        partes.append(color("Fluxo do destino: ", "YELLOW") + " • ".join(fluxo_bits))

    if col.returns:
        partes.append(color(f"Desfechos (return): {col.returns}", "TITLE"))

    partes.append(color("Epílogo — União: dados + fluxo + forma = Base viva.", "TITLE"))
    narrativa = "\n".join(partes)

    meta = {
        "title": nome_hist,
        "imports": col.imports,
        "from_imports": col.from_imports,
        "functions": col.funcs,
        "classes": col.classes,
        "assignments": col.assigns,
        "flow": {"ifs": col.ifs, "fors": col.fors, "whiles": col.whiles},
        "returns": col.returns
    }
    return narrativa, meta

# =========================
# Histórias
# =========================
def contar_historia():
    prologo_fractal()
    narrar("Aldeu Python — Portais e Artesãos", f"""
    Vogais (portais): {VOGAIS}
    Consoantes (artesãos): {CONSOANTES}
    """)

def demonstrar_codigo():
    engine = VEEBEngine()
    sim = engine.simular("Bllue", 22, 6)

    narrar("Resumo V.E.E.B (Base)", json.dumps({
        "perfil": asdict(sim["perfil"]),
        "classificacao": sim["classificacao"].value,
        "resumo": asdict(sim["resumo"]),
    }, ensure_ascii=False, indent=2))

# =========================
# CLI
# =========================
def build_argparser():
    p = argparse.ArgumentParser(description="KOBLLUX V.E.E.B — História + Conversor (ANSI)")
    p.add_argument("--explicar", metavar="ARQUIVO.py", help="Explica o código Python informado (AST → narrativa).")
    p.add_argument("--stdin", action="store_true", help="Ler o código da entrada padrão para explicar.")
    p.add_argument("--titulo", help="Título opcional para a narrativa do conversor.")
    p.add_argument("--so-narrativa", action="store_true", help="Somente narrativa (não executar a demo V.E.E.B).")
    p.add_argument("--out-txt", help="Salvar narrativa em .txt")
    p.add_argument("--out-json", help="Salvar narrativa + metadados em .json")
    p.add_argument("--no-color", action="store_true", help="Desativar cores ANSI na saída.")
    p.add_argument("--theme", choices=["default","noite","luz","cosmico"], default="default", help="Selecionar tema de cores ANSI.")
    p.add_argument("--auto-theme", action="store_true", help="Escolher tema automaticamente com base no código analisado.")
    p.add_argument("--summary-minimal", action="store_true", help="Exibir sumário apenas com contagens (modo explicação).")
    p.add_argument("--summary-detalhado", action="store_true", help="Exibir sumário detalhado com listas completas (modo explicação).")
    return p

def main(argv: Optional[List[str]] = None) -> int:
    args = build_argparser().parse_args(argv)

    if args.no_color:
        setattr(sys.modules[__name__], "NO_COLOR", True)
    else:
        apply_theme(args.theme)

    # Modo conversor
    if args.explicar or args.stdin:
        if args.explicar:
            try:
                source = open(args.explicar, "r", encoding="utf-8").read()
            except Exception as e:
                print(color(f"[Erro] Não consegui ler '{args.explicar}': {e}", "YELLOW"))
                return 1
            titulo = args.titulo or args.explicar
        else:
            source = sys.stdin.read()
            titulo = args.titulo or "Código via stdin"

        # Seleção semântica de tema (se solicitado e se não estiver --no-color)
        if args.auto_theme and not getattr(sys.modules[__name__], "NO_COLOR", False) and args.theme == "default":
            tema_auto, tema_reason = _analisar_tema_semantico(source)
            apply_theme(tema_auto)
            print(color(f"[auto-theme] Aplicado tema: {tema_auto} — Motivo: {tema_reason}", "GREEN"))
        narrativa, meta = explicar_codigo_fonte(source, titulo=titulo)
        if not getattr(sys.modules[__name__], "NO_COLOR", False):
            if args.auto_theme and args.theme == "default":
                meta["theme_aplicado"] = "auto:" + tema_auto
                meta["theme_motivo"] = tema_reason
            else:
                meta["theme_aplicado"] = "manual:" + args.theme
                meta["theme_motivo"] = "Selecionado manualmente"
        else:
            meta["theme_aplicado"] = "no-color"
            meta["theme_motivo"] = "Cores desativadas"
        narrar("Conversor Narrativo — Explicação", narrativa)
        if args.out_txt:
            open(args.out_txt, "w", encoding="utf-8").write(narrativa)
            print(color(f"[OK] Narrativa salva em {args.out_txt}", "GREEN"))
        if args.out_json:
            json_payload = {"narrative": narrativa, **meta}
            if args.summary_detalhado:
                # Inclui uma versão sem cor do sumário detalhado
                def _plain(txt):
                    return txt  # color() já será evitada no JSON; aqui não aplicamos cores
                json_payload["summary"] = _render_summary(meta, True, lambda t, _k=None: t)
            open(args.out_json, "w", encoding="utf-8").write(json.dumps(json_payload, ensure_ascii=False, indent=2))
            print(color(f"[OK] JSON salvo em {args.out_json}", "GREEN"))
        if args.so_narrativa:
            return 0

    # Modo padrão
    contar_historia()
    demonstrar_codigo()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
