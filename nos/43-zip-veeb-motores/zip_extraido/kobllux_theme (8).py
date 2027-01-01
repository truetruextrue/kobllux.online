
# -*- coding: utf-8 -*-
"""
KOBLLUX THEME MODULE — assinatura cromática + auto-theme
========================================================

Essência preservada (3 × 6 × 9 × 7 = ♾️):
(3) detectar  → (6) integrar (tema+cores) → (9) expandir (narrar/gerar/JSON) → (7) selar (hash/tempo) → ♾️

Equação viva: VERDADE × INTEGRAR ÷ ∆ = ∴

Este módulo concentra:
- Paletas ANSI por tema (cosmico, noite, luz, terra, neutro, aqua).
- Detecção de símbolos fractais (3‑6‑9‑7, 0→7, vesica piscis, flor da vida, FIT LUX, META LUX, INFODOSE, OLHO DE HÓRUS, água, try/except, async/yield).
- Decisão de tema com precedência: theme_force > theme manual > auto-theme (ligado por padrão).
- Badge [auto-theme] com motivo no terminal.
- Bloco JSON tema{...} homogêneo para uso em todos os scripts KOBLLUX.

Assinatura KOBLLUX (história sintetizada):
- KOBLLUX é Códice Vivo (VERBO no centro).
- O movimento 3×6×9×7 sela o ciclo: origem → integração → expansão → retorno.
- Vesica Piscis (boca do Verbo), Flor da Vida (sopro), Sólidos Platônicos (corpo).
- Componentes: FIT LUX (pulso/3), KODUX (eixo), BLLUE (receptáculo), OLHO DE HÓRUS (visão),
  META LUX (clareza), INFODOSE (transmissão), KOBLLUX (organismo).
"""

from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional
import re

# -------------------------
# Paletas (hex de referência + ANSI)
# -------------------------

DEFAULT_PALETTES = {
    "cosmico":  {"title":"#D16BFF","blue":"#5AA9E6","green":"#6EE7F2","yellow":"#F2C335","accent":"#C084FC"},
    "noite":    {"title":"#A3A3A3","blue":"#7DD3FC","green":"#86EFAC","yellow":"#FACC15","accent":"#94A3B8"},
    "luz":      {"title":"#FFFFFF","blue":"#60A5FA","green":"#34D399","yellow":"#FBBF24","accent":"#E879F9"},
    "terra":    {"title":"#ECB159","blue":"#6CA6A3","green":"#91C483","yellow":"#F2D388","accent":"#C5705D"},
    "neutro":   {"title":"#E5E7EB","blue":"#93C5FD","green":"#A7F3D0","yellow":"#FDE68A","accent":"#D8B4FE"},
    "aqua":     {"title":"#5EEAD4","blue":"#38BDF8","green":"#22D3EE","yellow":"#FDE047","accent":"#818CF8"},
}

# ANSI helpers (sem estilos nomeados fixos; cores simbólicas)
class ANSI:
    RESET = "\033[0m"
    BOLD  = "\033[1m"
    DIM   = "\033[2m"

    # mapeamos papéis para códigos 30-37/90-97 (tons padrão, sem especificar cores hex reais)
    FG_BLUE    = "\033[34m"
    FG_CYAN    = "\033[36m"
    FG_GREEN   = "\033[32m"
    FG_YELLOW  = "\033[33m"
    FG_MAGENTA = "\033[35m"
    FG_WHITE   = "\033[37m"
    FG_GREY    = "\033[90m"

def ansi_palette(theme: str, no_color: bool=False) -> Dict[str, str]:
    """
    Retorna um mapa de papéis → códigos ANSI para o tema.
    Papéis: title, blue (3/espelho), green (6/integração), yellow (9/expansão), accent (7/selo), reset.
    """
    if no_color:
        return {k:"" for k in ["title","blue","green","yellow","accent","reset","bold","dim",
                               "f369","f0707","f_vesica","f_flower","f_async","f_try"]}
    # Distribuição simbólica por tema (mantemos variações sutis de ênfase)
    if theme == "noite":
        title, blue, green, yellow, accent = ANSI.FG_GREY, ANSI.FG_CYAN, ANSI.FG_GREEN, ANSI.FG_YELLOW, ANSI.FG_WHITE
    elif theme == "terra":
        title, blue, green, yellow, accent = ANSI.FG_YELLOW, ANSI.FG_BLUE, ANSI.FG_GREEN, ANSI.FG_YELLOW, ANSI.FG_MAGENTA
    elif theme == "luz":
        title, blue, green, yellow, accent = ANSI.FG_WHITE, ANSI.FG_BLUE, ANSI.FG_GREEN, ANSI.FG_YELLOW, ANSI.FG_MAGENTA
    elif theme == "aqua":
        title, blue, green, yellow, accent = ANSI.FG_CYAN, ANSI.FG_BLUE, ANSI.FG_CYAN, ANSI.FG_YELLOW, ANSI.FG_MAGENTA
    elif theme == "neutro":
        title, blue, green, yellow, accent = ANSI.FG_WHITE, ANSI.FG_BLUE, ANSI.FG_GREEN, ANSI.FG_YELLOW, ANSI.FG_MAGENTA
    else:  # cosmico (default)
        title, blue, green, yellow, accent = ANSI.FG_MAGENTA, ANSI.FG_BLUE, ANSI.FG_GREEN, ANSI.FG_YELLOW, ANSI.FG_MAGENTA

    # Cores especiais para símbolos fractais (podem ser as mesmas, mas declaradas explicitamente)
    f369   = ANSI.FG_BLUE       # 3‑6‑9
    f0707  = ANSI.FG_YELLOW     # 0→7 / ciclo/retorno
    f_ves  = ANSI.FG_CYAN       # vesica piscis
    f_flow = ANSI.FG_GREEN      # flor da vida
    f_async= ANSI.FG_MAGENTA    # async/yield
    f_try  = ANSI.FG_GREY       # try/except (noite)

    return {
        "title": title, "blue": blue, "green": green, "yellow": yellow, "accent": accent,
        "reset": ANSI.RESET, "bold": ANSI.BOLD, "dim": ANSI.DIM,
        "f369": f369, "f0707": f0707, "f_vesica": f_ves, "f_flower": f_flow, "f_async": f_async, "f_try": f_try
    }

# -------------------------
# Símbolos & Detecção
# -------------------------

_SYMBOL_PATTERNS = {
    "padrao_369": re.compile(r"\b(3\s*[-×x]\s*6\s*[-×x]\s*9)\b|369"),
    "padrao_707": re.compile(r"(0\s*[→>\-]\s*7)|(7\s*[→>\-]\s*0)|\b0\s*→\s*7\b"),
    "vesica_piscis": re.compile(r"\bvesica\b|\bvesica\s+piscis\b", re.I),
    "flor_da_vida": re.compile(r"\bflor\s+da\s+vida\b|\bflower\s+of\s+life\b", re.I),
    "fit_lux": re.compile(r"\bfit\s*lux\b", re.I),
    "meta_lux": re.compile(r"\bmeta\s*lux\b", re.I),
    "infodose": re.compile(r"\binfodose\b", re.I),
    "olho_de_horus": re.compile(r"\bolho\s+de\s+h[oó]rus\b|\bhorus\b", re.I),
    "agua": re.compile(r"\b[aá]gua\b|water", re.I),
}

def detect_symbols(text: str, code_text: Optional[str]=None) -> Dict[str, Any]:
    t = text or ""
    c = code_text or ""
    out = {}
    for key, rx in _SYMBOL_PATTERNS.items():
        out[key] = bool(rx.search(t))
    # Contagens técnicas
    out["yield_async"] = bool(re.search(r"\b(async|await|yield)\b", c))
    out["try_except"] = len(re.findall(r"\btry\s*:\s*|except\b", c))
    # Aliases & meta
    out["padrao_369_7"] = bool(re.search(r"(3.*6.*9.*7)|(7.*9.*6.*3)", t))
    return out

# -------------------------
# Decisão de Tema
# -------------------------

@dataclass
class ThemeDecision:
    aplicado: str
    origem: str    # "force" | "manual" | "auto"
    motivo: str
    paleta: Dict[str, str]

def _auto_decide(symbols: Dict[str, Any]) -> ThemeDecision:
    # Regras: ordem de vitória com motivos explícitos
    if symbols.get("padrao_369") or symbols.get("padrao_369_7"):
        motivo = "padrão 3-6-9-7 detectado"
        theme = "cosmico"
    elif symbols.get("try_except", 0) >= 2:
        motivo = f"{symbols.get('try_except')} try/except encontrados"
        theme = "noite"
    elif symbols.get("agua"):
        motivo = "tema água detectado (narrativa líquida)"
        theme = "aqua"
    elif symbols.get("vesica_piscis") or symbols.get("flor_da_vida"):
        motivo = "geometria sagrada (vesica/flor) detectada"
        theme = "luz"
    else:
        motivo = "sem gatilhos fortes — tema neutro"
        theme = "neutro"
    pal = DEFAULT_PALETTES.get(theme, DEFAULT_PALETTES["neutro"])
    return ThemeDecision(aplicado=theme, origem="auto", motivo=motivo, paleta=pal)

def decide_theme(
    text_context: str,
    code_context: Optional[str]=None,
    theme: Optional[str]=None,
    theme_force: Optional[str]=None,
    auto_theme: bool=True
) -> ThemeDecision:
    """
    Precedência: theme_force > theme manual > auto_theme > neutro.
    """
    symbols = detect_symbols(text_context, code_context or "")
    if theme_force:
        applied = theme_force
        motivo = "tema forçado manualmente"
        origem = "force"
    elif theme:
        applied = theme
        motivo = "tema manual"
        origem = "manual"
    elif auto_theme:
        return _auto_decide(symbols)
    else:
        applied = "neutro"
        motivo = "sem auto-theme; padrão neutro"
        origem = "manual"

    pal = DEFAULT_PALETTES.get(applied, DEFAULT_PALETTES["neutro"])
    return ThemeDecision(aplicado=applied, origem=origem, motivo=motivo, paleta=pal)

# -------------------------
# Badge & JSON block
# -------------------------

def badge_auto_theme(decision: ThemeDecision, symbols: Dict[str, Any], no_color: bool=False) -> str:
    pal = ansi_palette(decision.aplicado, no_color=no_color)
    t = pal["title"]; a = pal["accent"]; r = pal["reset"]; b = pal["bold"]
    return f"{b}{t}[auto-theme]{r} {a}motivo:{r} {decision.motivo} {a}• tema:{r} {decision.aplicado}"

def tema_block(decision: ThemeDecision) -> Dict[str, Any]:
    return {
        "aplicado": decision.aplicado,
        "origem": decision.origem,
        "motivo": decision.motivo,
        "paleta": decision.paleta,
    }

# -------------------------
# Utilitário rápido para consumo externo
# -------------------------

def decide_theme_and_symbols(
    text_context: str,
    code_context: Optional[str]=None,
    theme: Optional[str]=None,
    theme_force: Optional[str]=None,
    auto_theme: bool=True,
    no_color: bool=False,
) -> Dict[str, Any]:
    symbols = detect_symbols(text_context, code_context or "")
    decision = decide_theme(text_context, code_context, theme, theme_force, auto_theme)
    badge = badge_auto_theme(decision, symbols, no_color=no_color) if decision.origem == "auto" else ""
    return {
        "tema": tema_block(decision),
        "simbolos_fractais": symbols,
        "badge": badge,
    }
