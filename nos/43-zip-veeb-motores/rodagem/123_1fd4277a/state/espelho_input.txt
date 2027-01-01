
# -*- coding: utf-8 -*-
"""
PROJETO V.E.E.B — Modelo Didático em Python
V.E.E.B = Vibração • Energia • Estrutura • Base

Este script ensina Python do zero usando analogias:
- Vogais (A, E, I, O, U): Atribuir, Escolher, Iterar, Organizar, Unir
- Consoantes: ferramentas/peças (Booleanos, Comentários, Definições, etc.)
- Verbos / Substantivos / Adjetivos: metáfora gramatical do código

Rodando:
    python veeb_model.py
"""

from typing import Dict, List

# ------------------------------------------------------------
# 0) Tabela de analogias
# ------------------------------------------------------------

VOGAIS = {
    "A": "Atribuição (variáveis e tipos)",
    "E": "Escolha (if/elif/else)",
    "I": "Iteração (for/while)",
    "O": "Organizar (funções)",
    "U": "Unir (listas/dicionários)",
}

CONSOANTES = {
    "B": "Booleanos (True/False)",
    "C": "Comentários (# explicações)",
    "D": "Definições (def)",
    "F": "Funções built-in (print, len, ... )",
    "L": "Loops (for, while)",
    "M": "Módulos (import ...)",
    "P": "Parâmetros (entradas da função)",
    "R": "Retorno (return)",
    "S": "Strings ("texto")",
    "T": "Tipos (int, float, bool, str ...)",
}

# ------------------------------------------------------------
# 1) Vogais na prática (funções pedagógicas)
# ------------------------------------------------------------

def A_atribuir(nome: str, idade: int, ativo: bool = True, cor: str = "azul", tamanho: str = "médio") -> Dict:
    """A — Atribuição: guarda dados básicos (substantivos + adjetivos)."""
    # Substantivos: nome, idade, perfil
    # Adjetivos: ativo, cor, tamanho
    perfil = {
        "nome": nome,
        "idade": idade,
        "ativo": ativo,
        "cor": cor,
        "tamanho": tamanho,
    }
    return perfil

def E_escolher(perfil: Dict) -> str:
    """E — Escolha: decide caminhos com base em uma condição (if/else)."""
    if perfil["idade"] >= 18:
        return "maior_de_idade"
    else:
        return "menor_de_idade"

def I_iterar(freq: int) -> List[int]:
    """I — Iteração: gera passos conforme a 'vibração' (frequência)."""
    passos = []
    for i in range(1, freq + 1):
        passos.append(i)  # movimento iterativo
    return passos

def O_organizar(registros: List[Dict]) -> Dict:
    """O — Organizar: agrega e resume (funções reutilizáveis)."""
    total_passos = sum(reg["energia"] for reg in registros)
    return {
        "qtd_registros": len(registros),
        "soma_energia": total_passos,
        "media_energia": total_passos / len(registros) if registros else 0.0,
    }

def U_unir(perfil: Dict, resumo: Dict) -> Dict:
    """U — Unir: junta coleções (listas/dicionários) em um estado final."""
    estado = {**perfil, **resumo}
    return estado

# ------------------------------------------------------------
# 2) V.E.E.B em código
# ------------------------------------------------------------

def veeb_simular(nome: str, idade: int, vibracao_freq: int = 3) -> Dict:
    """
    V — Vibração: controla quantas iterações executamos (freq).
    E — Energia: cresce a cada passo e abastece o sistema.
    E — Estrutura: registros (lista de dicionários) guardam o movimento.
    B — Base: estado final consolidado (snapshot).
    """
    # A (Atribuição) — substantivos + adjetivos
    perfil = A_atribuir(nome=nome, idade=idade, ativo=True, cor="azul", tamanho="médio")

    # E (Escolha)
    classificacao = E_escolher(perfil)

    # I (Iteração) — vibração controla os passos
    passos = I_iterar(vibracao_freq)

    # Estrutura de dados (unir registros)
    registros = []
    energia = 0
    for passo in passos:
        energia += passo  # energia sobe com o movimento
        registros.append({
            "passo": passo,
            "energia": energia,
            "classificacao": classificacao,
        })

    # O (Organizar) — resumo dos registros
    resumo = O_organizar(registros)

    # U (Unir) — salva um estado "Base"
    base = U_unir(perfil, resumo)

    # Informação adicional: gramatical
    verbos = ["print", "len", "append", "sum", "return"]
    substantivos = ["perfil", "registros", "passos", "energia", "base"]
    adjetivos = ["ativo=True", "cor='azul'", "tamanho='médio'"]

    resultado = {
        "VOGAIS": VOGAIS,
        "CONSOANTES": CONSOANTES,
        "perfil": perfil,
        "classificacao": classificacao,
        "passos": passos,
        "registros": registros,
        "resumo": resumo,
        "base": base,
        "gramatica": {
            "verbos": verbos,
            "substantivos": substantivos,
            "adjetivos": adjetivos,
        }
    }
    return resultado

# ------------------------------------------------------------
# 3) Demonstração
# ------------------------------------------------------------

def mostrar_tabelas_de_analogias():
    print("=== Vogais (pilares) ===")
    for k, v in VOGAIS.items():
        print(f"{k}: {v}")
    print("\n=== Consoantes (ferramentas) ===")
    for k, v in CONSOANTES.items():
        print(f"{k}: {v}")
    print()

def demo():
    # Exemplo simples usando valores padrão
    mostrar_tabelas_de_analogias()
    resultado = veeb_simular(nome="Maria", idade=19, vibracao_freq=4)

    # Impressões didáticas
    print("=== Perfil (A) ===")
    print(resultado["perfil"])

    print("\n=== Classificação (E) ===")
    print(resultado["classificacao"])

    print("\n=== Passos (I) ===")
    print(resultado["passos"])

    print("\n=== Registros (estrutura) ===")
    for reg in resultado["registros"]:
        print(reg)

    print("\n=== Resumo (O) ===")
    print(resultado["resumo"])

    print("\n=== Base (U) ===")
    print(resultado["base"])

    print("\n=== Gramática do Código ===")
    print("Verbos:", ", ".join(resultado["gramatica"]["verbos"]))
    print("Substantivos:", ", ".join(resultado["gramatica"]["substantivos"]))
    print("Adjetivos:", ", ".join(resultado["gramatica"]["adjetivos"]))

if __name__ == "__main__":
    demo()
