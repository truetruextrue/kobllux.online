
# -*- coding: utf-8 -*-
"""
kobllux_theme.py — Paletas KOBLLUX + detecção de tema
Fornece:
- THEMES: paletas hex
- ansi_palette(theme_name, no_color=False): retorna dict com funções de cor por papel
- detect_theme(context): decide tema e motivo a partir de um dicionário de sinais
- theme_block(theme, origin, reason): gera bloco de JSON com paleta e metadados
"""
from typing import Tuple, Dict

THEMES = {
    "cosmico":  {"title":"#D16BFF","blue":"#5AA9E6","green":"#6EE7F2","yellow":"#F2C335","accent":"#C084FC"},
    "noite":    {"title":"#8892B0","blue":"#517A98","green":"#5BA67A","yellow":"#B59A4A","accent":"#8A8FA1"},
    "luz":      {"title":"#F6D365","blue":"#66A6FF","green":"#A8FF78","yellow":"#FFD365","accent":"#FFE29A"},
    "terra":    {"title":"#7C5C3E","blue":"#3F88C5","green":"#6DBA6C","yellow":"#C2A33A","accent":"#8E6E53"},
    "neutro":   {"title":"#BBBBBB","blue":"#8AAAE5","green":"#8ED1A6","yellow":"#E1C542","accent":"#AAAAAA"},
}

ANSI_MAP = {
    "title": 95,   # magenta claro
    "blue": 94,
    "green": 92,
    "yellow": 93,
    "accent": 96,  # ciano
    "red": 91,
    "dim": 2,
    "bold": 1
}

def _wrap(code: int, s: str) -> str:
    return f"\033[{code}m{s}\033[0m"

def ansi_palette(theme_name: str, no_color: bool=False):
    """
    Retorna um dicionário com funções:
    c_title, c_blue, c_green, c_yellow, c_accent, c_red, c_dim, c_bold, reset
    que aplicam ANSI ou retornam o texto cru se no_color=True.
    """
    def _make(code):
        return (lambda s: s) if no_color else (lambda s: _wrap(code, s))
    return {
        "c_title":  _make(ANSI_MAP["title"]),
        "c_blue":   _make(ANSI_MAP["blue"]),
        "c_green":  _make(ANSI_MAP["green"]),
        "c_yellow": _make(ANSI_MAP["yellow"]),
        "c_accent": _make(ANSI_MAP["accent"]),
        "c_red":    _make(ANSI_MAP["red"]),
        "c_dim":    _make(ANSI_MAP["dim"]),
        "c_bold":   _make(ANSI_MAP["bold"]),
        "reset":    "" if no_color else "\033[0m",
    }

def detect_theme(context: Dict[str, bool]) -> Tuple[str, str]:
    """
    Decide o tema e retorna (tema, motivo).
    Prioridade: 3-6-9 -> cosmico; muitos_try_except/erros -> noite;
                async/yield -> luz; foco_arquivos/hashes -> terra; else neutro.
    """
    if context.get("has_369"):             return "cosmico", "padrão 3-6-9 detectado"
    if context.get("many_try_except") or context.get("had_errors"):
                                            return "noite", "camadas de exceção/erro em evidência"
    if context.get("has_async"):            return "luz", "fluxo assíncrono/geradores detectados"
    if context.get("focus_files"):          return "terra", "operações de arquivos/hashes/verificação"
    return "neutro", "sem sinal dominante"

def theme_block(theme: str, origin: str, reason: str) -> Dict[str, object]:
    pal = THEMES.get(theme, THEMES["neutro"])
    return {"aplicado": theme, "origem": origin, "motivo": reason, "paleta": pal}
