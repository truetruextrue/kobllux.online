"""Gera um mapa JSON das três camadas de um HTML, sem alterar a entrada."""
import argparse
from hashlib import sha256
from html.parser import HTMLParser
from itertools import accumulate
import json
from pathlib import Path
import re


# A expressão opera sobre a tag original, antes de decodificar entidades HTML.
ATTR = re.compile(r"""\s+([^\s=/>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?""")
JS = {"", "module", "text/javascript", "application/javascript",
      "text/ecmascript", "application/ecmascript"}


class Mapa(HTMLParser):
    def __init__(self, raw):
        super().__init__(convert_charrefs=False)
        self.raw = raw
        self.source = raw.decode("utf-8")
        self.lines = [0] + [m.end() for m in re.finditer("\n", self.source)]
        self.byte_offsets = list(accumulate((len(c.encode("utf-8")) for c in self.source), initial=0))
        self.spans = []
        self.refs = {"Filho": [], "Espírito Santo": []}
        self.body = None

    def char_offset(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        start = self.char_offset()
        for match in ATTR.finditer(self.get_starttag_text()):
            key = match[1].lower()
            layer = "Filho" if key == "style" else "Espírito Santo" if key.startswith("on") else None
            if layer and match.lastindex and match.lastindex > 1:
                a, b = match.span(match.lastindex)
                if a < b:
                    self.spans.append((start + a, start + b, layer))
        if tag == "link" and "stylesheet" in (attrs.get("rel") or "").lower().split() and attrs.get("href"):
            self.refs["Filho"].append(attrs["href"])
        if tag == "script" and attrs.get("src"):
            self.refs["Espírito Santo"].append(attrs["src"])
        mime = (attrs.get("type") or "").lower().split(";")[0].strip()
        if tag == "style" and mime in {"", "text/css"}:
            self.body = "Filho"
        elif tag == "script" and mime in JS:
            self.body = "Espírito Santo"

    def handle_data(self, data):
        if self.body and data:
            start = self.char_offset()
            self.spans.append((start, start + len(data), self.body))

    def handle_endtag(self, tag):
        if tag in {"style", "script"}:
            self.body = None

    def report(self):
        layers = {name: {"peso": "1/3", "bytes": 0, "faixas": []}
                  for name in ("Pai", "Filho", "Espírito Santo")}

        def add(name, start, end):
            if end > start:
                layers[name]["bytes"] += end - start
                layers[name]["faixas"].append([start, end])

        cursor = 0
        for first, last, layer in sorted(self.spans):
            start, end = self.byte_offsets[first], self.byte_offsets[last]
            if not cursor <= start <= end <= len(self.raw):
                raise ValueError("Faixas sobrepostas ou fora do arquivo")
            add("Pai", cursor, start)
            add(layer, start, end)
            cursor = end
        add("Pai", cursor, len(self.raw))
        for name, refs in self.refs.items():
            layers[name]["referencias_externas"] = refs
        return {"schema": "kobllux.trindade.v1", "sha256": sha256(self.raw).hexdigest(),
                "total_bytes": len(self.raw), "camadas": layers}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("html", type=Path)
    path = cli.parse_args().html
    raw = path.read_bytes()
    parser = Mapa(raw)
    parser.feed(parser.source)
    parser.close()
    print(json.dumps(parser.report(), indent=2, ensure_ascii=False))
