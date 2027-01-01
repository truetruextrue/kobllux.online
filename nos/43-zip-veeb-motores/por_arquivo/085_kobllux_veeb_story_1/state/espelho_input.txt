
# -*- coding: utf-8 -*-
"""
KOBLLUX: Prompt Semente de Organização Fractal + Conversor Narrativo
2023-11-15 | Categoria: fractais

Funções principais:
1) História + simulação V.E.E.B (como antes)
2) Modo conversor: --explicar <arquivo.py>  → Lê o código, analisa com AST e
   gera uma explicação narrativa no estilo KOBLLUX/V.E.E.B.

Princípios simbólicos:
- Autoespelhamento (3-6-9)  •  Ressonância (432/528/741)  •  Emergência (0→7→♾️)
"""

from dataclasses import dataclass, asdict
from enum import Enum
from typing import List, Dict, Any, Iterable, Optional
import argparse
import ast
import textwrap
import sys

# ------------------------------
# V.E.E.B — Vibração, Energia, Estrutura, Base
# ------------------------------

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

# ------------------------------
# Analogias (Vogais e Consoantes)
# ------------------------------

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

# ------------------------------
# Narrador: imprime a história
# ------------------------------

def narrar(titulo: str, texto: str) -> None:
    barra = "─" * 72
    print("\n" + barra)
    print("✦ " + titulo)
    print(barra)
    print(textwrap.dedent(texto).strip() + "\n")

# ------------------------------
# Motor didático V.E.E.B
# ------------------------------

class VEEBEngine:
    """Arquitetura simples para encenar a fábula em código executável."""

    # A — Atribuir
    def A_atribuir(self, nome: str, idade: int,
                   ativo: bool = True, cor: str = "azul", tamanho: str = "médio") -> Perfil:
        return Perfil(nome=nome.strip(), idade=int(idade), ativo=ativo, cor=cor, tamanho=tamanho)

    # E — Escolher
    def E_escolher(self, perfil: Perfil) -> Classificacao:
        return Classificacao.MAIOR if perfil.idade >= 18 else Classificacao.MENOR

    # I — Iterar (Vibração)
    def I_iterar(self, freq: int) -> List[int]:
        if freq <= 0:
            raise ValueError("freq deve ser positiva")
        return list(range(1, freq + 1))

    # O — Organizar (Estrutura -> Resumo)
    def O_organizar(self, registros: List[Registro]) -> Resumo:
        if not registros:
            return Resumo(0, 0, 0.0)
        soma = sum(r.energia for r in registros)
        media = soma / len(registros)
        return Resumo(len(registros), soma, media)

    # U — Unir (Base consolidada)
    def U_unir(self, perfil: Perfil, resumo: Resumo) -> Dict[str, Any]:
        return {**asdict(perfil), **asdict(resumo)}

    # Execução completa
    def simular(self, nome: str, idade: int, vibracao_freq: int = 4) -> Dict[str, Any]:
        perfil = self.A_atribuir(nome, idade)
        classificacao = self.E_escolher(perfil)
        passos = self.I_iterar(vibracao_freq)

        energia = 0
        registros: List[Registro] = []
        for passo in passos:
            energia += passo
            registros.append(Registro(passo=passo, energia=energia, classificacao=classificacao))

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

# ------------------------------
# Sistema fractal inspirado no prompt KOBLLUX
# ------------------------------

TRIADICA = [3, 6, 9]            # Autoespelhamento (3 → 6 → 9)
CICLO_0_7 = list(range(0, 8))   # Emergência (0 → 7) e retorno simbólico ao ∞
FREQS = {                       # Ressonância simbólica
    "micro": 432,  # som
    "meso": 528,   # harmonia
    "macro": 741,  # purificação
}

@dataclass
class Camada:
    nome: str
    escala: int
    frequencia: int

def autoespelhamento(padrao: Iterable[int], escalar: int) -> List[int]:
    """Repete um padrão multiplicando por uma escala: micro→meso→macro."""
    return [p * escalar for p in padrao]

def ressonancia(camada: Camada) -> str:
    """Mensagem simbólica de sintonia entre camadas via frequência."""
    return f"[{camada.nome}] f≈{camada.frequencia}Hz — ressoa com {TRIADICA}"

def emergencia_ciclica(ciclo: Iterable[int]) -> List[str]:
    """Marca o surgimento do 0 ao 7 e o retorno ao infinito (♾️)."""
    trilha = [f"passo:{c}" for c in ciclo]
    trilha.append("retorno: ♾️")
    return trilha

def encenar_fractal() -> Dict[str, Any]:
    micro = Camada("micro", escala=1, frequencia=FREQS["micro"])
    meso  = Camada("meso",  escala=2, frequencia=FREQS["meso"])
    macro = Camada("macro", escala=3, frequencia=FREQS["macro"])

    espelho_micro = autoespelhamento(TRIADICA, micro.escala)
    espelho_meso  = autoespelhamento(TRIADICA, meso.escala)
    espelho_macro = autoespelhamento(TRIADICA, macro.escala)

    trilha_emerg = emergencia_ciclica(CICLO_0_7)

    return {
        "espelhos": {
            "micro": espelho_micro,
            "meso":  espelho_meso,
            "macro": espelho_macro,
        },
        "ressonancia": [
            ressonancia(micro),
            ressonancia(meso),
            ressonancia(macro),
        ],
        "emergencia": trilha_emerg,
    }

# ------------------------------
# Conversor narrativo (AST → História)
# ------------------------------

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
        self.raises: int = 0
        self.trys: int = 0
        self.withs: int = 0
        self.comps: Dict[str, int] = {"list":0, "dict":0, "set":0, "gen":0}
        self.lambdas: int = 0
        self.decorators: int = 0
        self.yields: int = 0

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
        if node.args.vararg: args.append("*" + node.args.vararg.arg)
        if node.args.kwarg: args.append("**" + node.args.kwarg.arg)
        self.funcs.append({"name": node.name, "args": args, "decorators": len(node.decorator_list)})
        self.decorators += len(node.decorator_list)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self.visit_FunctionDef(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        methods = [n.name for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
        bases = [ast.unparse(b) if hasattr(ast, "unparse") else getattr(b, 'id', '?') for b in node.bases]
        self.classes.append({"name": node.name, "methods": methods, "bases": bases, "decorators": len(node.decorator_list)})
        self.decorators += len(node.decorator_list)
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

    def visit_Raise(self, node: ast.Raise) -> None:
        self.raises += 1
        self.generic_visit(node)

    def visit_Try(self, node: ast.Try) -> None:
        self.trys += 1
        self.generic_visit(node)

    def visit_With(self, node: ast.With) -> None:
        self.withs += 1
        self.generic_visit(node)

    def visit_Lambda(self, node: ast.Lambda) -> None:
        self.lambdas += 1
        self.generic_visit(node)

    def visit_Yield(self, node: ast.Yield) -> None:
        self.yields += 1
        self.generic_visit(node)

    def visit_ListComp(self, node: ast.ListComp) -> None:
        self.comps["list"] += 1
        self.generic_visit(node)

    def visit_DictComp(self, node: ast.DictComp) -> None:
        self.comps["dict"] += 1
        self.generic_visit(node)

    def visit_SetComp(self, node: ast.SetComp) -> None:
        self.comps["set"] += 1
        self.generic_visit(node)

    def visit_GeneratorExp(self, node: ast.GeneratorExp) -> None:
        self.comps["gen"] += 1
        self.generic_visit(node)

def explicar_codigo_fonte(source: str, titulo: Optional[str] = None) -> str:
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        return f"[Erro] Não consegui analisar o código (SyntaxError): {e}"

    col = ColetorAST()
    col.visit(tree)

    nome_hist = titulo or "Código analisado"
    partes = []

    partes.append(f"Prólogo — O viajante chega com o pergaminho: “{nome_hist}”.")
    if col.imports or col.from_imports:
        partes.append("Na entrada, apresenta as ferramentas do Conselho das Consoantes (imports):")
        if col.imports:
            partes.append("  • Módulos: " + ", ".join(sorted(set(col.imports))))
        if col.from_imports:
            partes.append("  • De módulos específicos: " + " | ".join(col.from_imports))

    if col.classes:
        for c in col.classes:
            bases = f" (bases: {', '.join(c['bases'])})" if c['bases'] else ""
            partes.append(f"Encontra a Casa-Forma ‘class {c['name']}’{bases}, com {len(c['methods'])} métodos.")

    if col.funcs:
        partes.append("Portais de ação (funções) se abrem pelo caminho:")
        for f in col.funcs:
            arglist = ", ".join(f["args"]) if f["args"] else "sem parâmetros"
            deco = f['decorators']
            deco_txt = f" com {deco} selo(s) de ritual (decorators)" if deco else ""
            partes.append(f"  • def {f['name']}({arglist}){deco_txt}")

    if col.assigns:
        partes.append("Objetos recebem nomes (atribuições): " + ", ".join(sorted(set(col.assigns))))

    # Estradas e Portais (controle de fluxo)
    fluxo = []
    if col.ifs: fluxo.append(f"portais de escolha (if): {col.ifs}")
    if col.fors: fluxo.append(f"estradas de passos (for): {col.fors}")
    if col.whiles: fluxo.append(f"ciclos de vigília (while): {col.whiles}")
    if col.trys: fluxo.append(f"salas de destino (try/except): {col.trys}")
    if col.withs: fluxo.append(f"salas de contexto (with): {col.withs}")
    if fluxo:
        partes.append("O viajante percorre o fluxo do destino: " + " • ".join(fluxo))

    if any(col.comps.values()) or col.lambdas or col.yields:
        extras = []
        if col.comps["list"]: extras.append(f"geometrias de lista (list comp): {col.comps['list']}")
        if col.comps["dict"]: extras.append(f"dicionários em fractal (dict comp): {col.comps['dict']}")
        if col.comps["set"]: extras.append(f"conjuntos em fractal (set comp): {col.comps['set']}")
        if col.comps["gen"]: extras.append(f"correntes discretas (generator exp): {col.comps['gen']}")
        if col.lambdas: extras.append(f"funções efêmeras (lambda): {col.lambdas}")
        if col.yields: extras.append(f"rotas latentes (yield): {col.yields}")
        partes.append("Tecidos especiais aparecem no mapa: " + " • ".join(extras))

    if col.returns or col.raises:
        final = []
        if col.returns: final.append(f"registros entregues (return): {col.returns}")
        if col.raises: final.append(f"alertas do destino (raise): {col.raises}")
        partes.append("Desfechos do caminho: " + " • ".join(final))

    partes.append("Epílogo — O que se revela é a união: dados + fluxo + forma = Base viva.")
    return "\n".join(partes)

# ------------------------------
# História impressa no console (modo V.E.E.B)
# ------------------------------

def contar_historia() -> None:
    narrar("Prólogo — A Aldeia Python",
    """
    Havia uma aldeia chamada Python, onde as VOGAIS eram portais do caminho:
    A (Atribuir), E (Escolher), I (Iterar), O (Organizar), U (Unir).
    As CONSOANTES eram artesãs, cada qual com sua ferramenta e ofício.
    No centro da aldeia, o arquiteto VEEB guiava os viajantes pela Jornada de Cinco Passos.
    """)

    narrar("A Jornada de Cinco Passos (V.E.E.B)",
    """
    1) Atribuir — o viajante recebe nome, idade e manto azul (atributos).
    2) Escolher  — o Portal decide seu selo: maior ou menor de idade.
    3) Iterar    — a Estrada dos Passos acumula energia a cada etapa.
    4) Organizar — a Biblioteca conta e resume a epopeia do caminho.
    5) Unir      — a Base registra tudo: identidade + resumo = memória viva.
    """)

    narrar("KOBLLUX — Organização Fractal Viva",
    """
    Em todo lugar, o Mesmo Movimento: padrões que se repetem (3-6-9),
    ciclos que emergem do zero e retornam ao infinito (0→7→♾️),
    e frequências que alinham micro, meso e macro (432/528/741).
    O sistema canta em ressonância e espelha-se a si mesmo.
    """)

def demonstrar_codigo() -> None:
    # Encenar V.E.E.B
    engine = VEEBEngine()
    sim = engine.simular(nome="Bllue", idade=22, vibracao_freq=6)

    narrar("Demonstração V.E.E.B — Resultado",
    f"""
    Perfil: {asdict(sim["perfil"])}
    Classificação: {sim["classificacao"].value}
    Passos: {sim["passos"]}
    Resumo: {asdict(sim["resumo"])}
    Base:   {sim["base"]}
    """)

    # Encenar o fractal KOBLLUX
    fractal = encenar_fractal()
    narrar("Autoespelhamento — 3 • 6 • 9",
    f"""
    micro: {fractal["espelhos"]["micro"]}
    meso:  {fractal["espelhos"]["meso"]}
    macro: {fractal["espelhos"]["macro"]}
    """)

    narrar("Ressonância Harmônica — 432 • 528 • 741",
    "\n".join(fractal["ressonancia"]))

    narrar("Emergência Cíclica — 0 → 7 → ♾️",
    f"""
    trilha: {fractal["emergencia"]}
    """)

def mostrar_alfabeto() -> None:
    narrar("Alfabeto do Código — Vogais & Consoantes",
    f"""
    VOGAIS: {VOGAIS}
    CONSOANTES: {CONSOANTES}
    """)

# ------------------------------
# CLI
# ------------------------------

def build_argparser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="KOBLLUX V.E.E.B — História + Conversor Narrativo de Código")
    p.add_argument("--explicar", metavar="ARQUIVO.py", help="Explica o código Python informado (AST → narrativa).")
    p.add_argument("--stdin", action="store_true", help="Ler o código da entrada padrão para explicar.")
    p.add_argument("--titulo", help="Título opcional para a narrativa do conversor.")
    p.add_argument("--so-narrativa", action="store_true", help="Somente narrativa (não executar a demo V.E.E.B).")
    return p

def main(argv: Optional[List[str]] = None) -> int:
    args = build_argparser().parse_args(argv)

    # Modo conversor (explicar arquivo ou stdin)
    if args.explicar or args.stdin:
        if args.explicar:
            try:
                with open(args.explicar, "r", encoding="utf-8") as f:
                    source = f.read()
            except Exception as e:
                print(f"[Erro] Não consegui ler '{args.explicar}': {e}")
                return 1
            titulo = args.titulo or args.explicar
        else:
            source = sys.stdin.read()
            titulo = args.titulo or "Código via stdin"

        narrativa = explicar_codigo_fonte(source, titulo=titulo)
        narrar("Conversor Narrativo — Explicação do Código", narrativa)
        if args.so_narrativa:
            return 0

    # Modo padrão (história + demo + alfabeto)
    contar_historia()
    demonstrar_codigo()
    mostrar_alfabeto()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
