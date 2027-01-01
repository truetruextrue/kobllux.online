
# -*- coding: utf-8 -*-
"""
KOBLLUX Theme — paletas ANSI e metadados cromáticos.
"""

PALETTES = {
    "cosmico": {
        "title": "#D16BFF",
        "blue":  "#5AA9E6",
        "green": "#6EE7F2",
        "yellow":"#F2C335",
        "accent":"#C084FC",
        "ansi": {
            "title": "\033[95m",
            "text":  "\033[94m",
            "note":  "\033[96m",
            "ok":    "\033[92m",
            "warn":  "\033[93m",
            "err":   "\033[91m",
            "reset": "\033[0m"
        }
    },
    "neutro": {
        "title": "#FFFFFF",
        "blue":  "#A0AEC0",
        "green": "#A3BFA8",
        "yellow":"#D6C98E",
        "accent":"#B0B0B0",
        "ansi": {
            "title": "\033[97m",
            "text":  "\033[37m",
            "note":  "\033[90m",
            "ok":    "\033[92m",
            "warn":  "\033[93m",
            "err":   "\033[91m",
            "reset": "\033[0m"
        }
    }
}

def detect_theme(text: str) -> tuple[str, str]:
    # Preferir cósmico se 3x6x9x7 detectado; senão neutro
    if (("3×6×9×7" in text) or re.search(r"3\s*[x×]\s*6\s*[x×]\s*9\s*[x×]\s*7", text)):
        return "cosmico", "padrão 3-6-9-7 detectado"
    return "neutro", "nenhum padrão prioritário detectado"

import re
