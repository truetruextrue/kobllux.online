
# -*- coding: utf-8 -*-
"""
KOBLLUX: Prompt Semente de Organização Fractal + Conversor Narrativo com Exportação
"""

from dataclasses import dataclass, asdict
from enum import Enum
from typing import List, Dict, Any, Iterable, Optional
import argparse
import ast
import textwrap
import sys
import json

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

VOGAIS: Dict[str, str] = {
    "A": "Atribuição (variáveis e tipos)",
    "E": "Escolha (if/elif/else)",
    "I": "Iteração (for/while)",
    "O": "Organizar (funções)",
    "U": "Unir (listas/dicionários)",
}

CONSOANTES: Dict[str, str] = {c: f"Função simbólica {c}" for c in
    "BCDFGHJKLMNPQRSTVWXYZ"
}

# ------------------------------
# Narrador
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
    def A_atribuir(self, nome: str, idade: int,
                   ativo: bool = True, cor: str = "azul", tamanho: str = "médio") -> Perfil:
        return Perfil(nome=nome.strip(), idade=int(idade), ativo=ativo, cor=cor, tamanho=tamanho)

    def E_escolher(self, perfil: Perfil) -> Classificacao:
        return Classificacao.MAIOR if perfil.idade >= 18 else Classificacao.MENOR

    def I_iterar(self, freq: int) -> List[int]:
        if freq <= 0:
            raise ValueError("freq deve ser positiva")
        return list(range(1, freq + 1))

    def O_organizar(self, registros: List[Registro]) -> Resumo:
        if not registros:
            return Resumo(0, 0, 0.0)
        soma = sum(r.energia for r in registros)
        media = soma / len(registros)
        return Resumo(len(registros), soma, media)

    def U_unir(self, perfil: Perfil, resumo: Resumo) -> Dict[str, Any]:
        return {**asdict(perfil), **asdict(resumo)}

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
# Sistema fractal
# ------------------------------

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

# ------------------------------
# Conversor narrativo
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

def explicar_codigo_fonte(source: str, titulo: Optional[str] = None):
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        return f"[Erro] {e}", {"error": str(e)}
    col = ColetorAST()
    col.visit(tree)
    nome_hist = titulo or "Código analisado"
    partes = [f"Prólogo — O viajante chega com o pergaminho: “{nome_hist}”."]
    if col.imports:
        partes.append("Ferramentas: " + ", ".join(col.imports))
    if col.from_imports:
        partes.append("Ferramentas específicas: " + " | ".join(col.from_imports))
    if col.classes:
        partes.append("Classes: " + ", ".join(c['name'] for c in col.classes))
    if col.funcs:
        partes.append("Funções: " + ", ".join(f['name'] for f in col.funcs))
    if col.assigns:
        partes.append("Atribuições: " + ", ".join(col.assigns))
    if col.ifs or col.fors or col.whiles:
        partes.append(f"Fluxos: if={col.ifs}, for={col.fors}, while={col.whiles}")
    if col.returns:
        partes.append(f"Retornos: {col.returns}")
    partes.append("Epílogo — união de dados e fluxo.")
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

# ------------------------------
# História padrão
# ------------------------------

def contar_historia():
    narrar("Prólogo", "As vogais e consoantes se reúnem para formar o código.")
    narrar("Estrutura V.E.E.B", str(VOGAIS) + "\n" + str(CONSOANTES))

def demonstrar_codigo():
    engine = VEEBEngine()
    sim = engine.simular("Bllue", 22, 4)
    narrar("Demonstração", str(sim["base"]))

# ------------------------------
# CLI
# ------------------------------

def build_argparser():
    p = argparse.ArgumentParser()
    p.add_argument("--explicar", help="Arquivo .py para explicar")
    p.add_argument("--stdin", action="store_true", help="Ler código da entrada padrão")
    p.add_argument("--titulo", help="Título da narrativa")
    p.add_argument("--so-narrativa", action="store_true", help="Não rodar demo padrão")
    p.add_argument("--out-txt", help="Salvar narrativa em .txt")
    p.add_argument("--out-json", help="Salvar narrativa + metadados em .json")
    return p

def main(argv=None):
    args = build_argparser().parse_args(argv)
    if args.explicar or args.stdin:
        if args.explicar:
            source = Path(args.explicar).read_text(encoding="utf-8")
            titulo = args.titulo or args.explicar
        else:
            source = sys.stdin.read()
            titulo = args.titulo or "Código via stdin"
        narrativa, meta = explicar_codigo_fonte(source, titulo)
        narrar("Narrativa", narrativa)
        if args.out_txt:
            Path(args.out_txt).write_text(narrativa, encoding="utf-8")
            print(f"[OK] Narrativa salva em {args.out_txt}")
        if args.out_json:
            Path(args.out_json).write_text(json.dumps({"narrative": narrativa, **meta}, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"[OK] JSON salvo em {args.out_json}")
        if args.so_narrativa:
            return 0
    contar_historia()
    demonstrar_codigo()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
