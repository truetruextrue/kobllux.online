# -*- coding: utf-8 -*-
"""
kobllux_theme.py — Paletas e auto-theme para a família KOBLLUX.
Assinatura 3×6×9×7: detectar → integrar → expandir → selar → ♾️
"""
PALETTES = {
    "cosmico": {"title":"#D16BFF","blue":"#5AA9E6","green":"#6EE7F2","yellow":"#F2C335","accent":"#C084FC"},
    "noite":   {"title":"#94A3B8","blue":"#60A5FA","green":"#34D399","yellow":"#FBBF24","accent":"#F472B6"},
    "luz":     {"title":"#F5F5F4","blue":"#3B82F6","green":"#22C55E","yellow":"#EAB308","accent":"#A855F7"},
    "terra":   {"title":"#A3A380","blue":"#4F46E5","green":"#84CC16","yellow":"#CA8A04","accent":"#D97706"},
    "neutro":  {"title":"#CBD5E1","blue":"#64748B","green":"#94A3B8","yellow":"#E2E8F0","accent":"#A1A1AA"},
}

def detect_theme(context: str) -> tuple[str,str]:
    """Decide o tema a partir de sinais semânticos no texto."""
    ctx = context.lower()
    if "3×6×9×7" in context or "3-6-9" in ctx or "3‑6‑9" in ctx:
        return "cosmico", "padrão 3-6-9 detectado"
    if "try:" in ctx and "except" in ctx:
        return "noite", "camadas de exceção/erro em evidência"
    if "async" in ctx or "await" in ctx or "yield" in ctx:
        return "luz", "fluxo assíncrono/geradores detectados"
    if "obj" in ctx or "hash" in ctx or "sha256" in ctx or "md5" in ctx:
        return "terra", "operações de arquivos/hashes detectadas"
    return "neutro", "sem sinal dominante"

# ANSI helpers (básico, mapeando logicamente a paleta para 8/16 cores)
ANSI = {
    "reset": "\x1b[0m",
    "bold": "\x1b[1m",
    "title": "\x1b[95m",   # magenta claro
    "blue": "\x1b[94m",
    "green": "\x1b[92m",
    "yellow": "\x1b[93m",
    "accent": "\x1b[35m",  # magenta
}

def colorize(section: str, text: str, enable=True) -> str:
    if not enable: return text
    code = ANSI.get(section, "")
    return f"{code}{text}{ANSI['reset']}" if code else text
