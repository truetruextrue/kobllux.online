# kobllux_theme.py
# -*- coding: utf-8 -*-
ANSI = {
    "reset": "\x1b[0m",
    "bold": "\x1b[1m",
    "dim": "\x1b[2m",
    "underline": "\x1b[4m",
}

PALETTES = {
    "cosmico": {"title":"\x1b[38;2;209;107;255m","blue":"\x1b[38;2;90;169;230m","green":"\x1b[38;2;110;231;242m","yellow":"\x1b[38;2;242;195;53m","accent":"\x1b[38;2;192;132;252m"},
    "noite":   {"title":"\x1b[38;2;120;144;255m","blue":"\x1b[38;2;140;160;255m","green":"\x1b[38;2;160;200;210m","yellow":"\x1b[38;2;220;220;180m","accent":"\x1b[38;2;200;150;255m"},
    "luz":     {"title":"\x1b[38;2;255;176;0m","blue":"\x1b[38;2;0;170;255m","green":"\x1b[38;2;0;210;180m","yellow":"\x1b[38;2;250;210;60m","accent":"\x1b[38;2;255;120;80m"},
    "terra":   {"title":"\x1b[38;2;190;120;60m","blue":"\x1b[38;2;80;140;200m","green":"\x1b[38;2;100;190;120m","yellow":"\x1b[38;2;210;180;80m","accent":"\x1b[38;2;180;120;200m"},
    "neutro":  {"title":"\x1b[37m","blue":"\x1b[36m","green":"\x1b[32m","yellow":"\x1b[33m","accent":"\x1b[35m"},
}

def detect_theme(text):
    t = "neutro"; motivo="sem sinal dominante"
    if any(x in text for x in ["3×6×9×7","3-6-9","3‑6‑9"]): t="cosmico"; motivo="padrão 3-6-9 detectado"
    elif "try:" in text and "except" in text: t="noite"; motivo="camadas de exceção/erro em evidência"
    elif any(x in text for x in ["async ", "await ", "yield "]): t="luz"; motivo="fluxo assíncrono/geradores detectados"
    elif any(x in text for x in [".obj", "hash", "md5", "sha256"]): t="terra"; motivo="operações de arquivos/hashes/verificação"
    return t, motivo

def palette(theme, no_color=False):
    if no_color: 
        return {k:"" for k in ["title","blue","green","yellow","accent"]} | {"reset":""}
    return dict(PALETTES.get(theme, PALETTES["neutro"])) | {"reset": ANSI["reset"]}

def apply_title(s, pal):
    return f'{pal["title"]}{s}{pal["reset"]}'
