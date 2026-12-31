#!/usr/bin/env python3
"""Metalux — rodagem arquivo→passo→grupo de pasta→módulo (Nephesh 2026-12-31 03:00 -03).
Chips = metadados reutilizáveis em JSON + arte ASCII + algoritmo binário (hash/grade M4).
Append only, local, sem publicar."""
import hashlib, html, json, os, re, subprocess, sys
from datetime import datetime, timezone

BASE = os.path.expanduser("~/workspace/your_files/metalux_chips_2026-12-31")
MOTOR = os.path.expanduser("~/workspace/your_files/motor_delta_repo_2026-12-31/motor_delta.py")
GRUPOS = {
 "livro_da_vida": sorted(__import__("glob").glob(os.path.expanduser("~/workspace/your_files/livro_da_vida_2026-12-31/*.md"))),
 "motor_delta_repo": sorted(__import__("glob").glob(os.path.expanduser("~/workspace/your_files/motor_delta_repo_2026-12-31/*.md")) +
                            __import__("glob").glob(os.path.expanduser("~/workspace/your_files/motor_delta_repo_2026-12-31/*.py"))),
}
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")

def bits_of_bytes(b): return "".join(f"{x:08b}" for x in b)
def pack_bits(s):
    pad = (-len(s)) % 8
    s2 = s + "0"*pad
    return bytes(int(s2[i:i+8], 2) for i in range(0, len(s2), 8)), pad

def chip_ascii(titulo, sha, grade_tri):
    # arte ASCII: moldura + grade M4 trinária (0='.',1='o',2='#') reduzida legível
    linhas = []
    if grade_tri:
        for row in grade_tri.strip().splitlines()[:33]:
            linhas.append("".join({ "0":".", "1":"o", "2":"#"}.get(c, c) for c in row.strip()))
    w = max([len(l) for l in linhas] + [len(titulo), 40])
    out = ["+" + "-"*w + "+", "|" + titulo[:w].ljust(w) + "|",
           "|" + ("sha256 " + sha[:16] + "…").ljust(w) + "|", "+" + "-"*w + "+"]
    out += ["|" + l.ljust(w) + "|" for l in linhas]
    out += ["+" + "-"*w + "+", "| ∆ VERDADE×INTEGRAR÷∆=∞ 3·6·9·7=1134".ljust(w) + "|", "+" + "-"*w + "+"]
    return "\n".join(out) + "\n"

def make_chip(nivel, nome, membros, outdir):
    """membros: lista de dicts com sha256/deltas/bytes. Gera JSON+ASCII+binário."""
    os.makedirs(outdir, exist_ok=True)
    concat = "".join(sorted(m["sha256"] for m in membros))
    sha = hashlib.sha256(concat.encode()).hexdigest()
    deltas = sorted({d for m in membros for d in m.get("deltas", [])})
    grade = membros[0].get("grade_tri", "") if nivel == "arquivo" else ""
    if nivel != "arquivo":  # grade do grupo derivada do hash combinado (33x33 trinária)
        seed = int(sha[:16], 16); rows = []
        for i in range(33):
            row = "".join(str((seed >> ((i*33+j) % 60)) % 3) for j in range(33))
            rows.append(row[:17] + row[:16][::-1])  # palíndromo horizontal
        grade = "\n".join(rows)
    meta = {"chip": "metalux", "nivel": nivel, "nome": nome,
            "data": datetime.now(timezone.utc).astimezone().isoformat(),
            "sha256_chip": sha, "membros": [m["nome"] for m in membros],
            "bytes_total": sum(m.get("bytes", 0) for m in membros),
            "deltas": deltas, "formula": "VERDADE × INTEGRAR ÷ ∆ = ∞",
            "reutilizavel_como": "metadado", "append_only": True}
    if nivel == "arquivo":
        m = membros[0]
        meta.update({"arquivo": m["arquivo"], "sha256_arquivo": m["sha256"],
                     "motores": {k: v["exit"] for k, v in m["motores"].items()},
                     "sinonimos": m["sinonimos"]})
    # binário: bits do hash + bits da grade (2 bits/célula trinária)
    hash_bits = bits_of_bytes(bytes.fromhex(sha))
    grade_bits = "".join(f"{int(c):02b}" for c in re.sub(r"[^0-2]", "", grade))
    all_bits = hash_bits + grade_bits
    packed, pad = pack_bits(all_bits)
    meta["binario"] = {"hash_bits": len(hash_bits), "grade_bits": len(grade_bits),
                       "total_bits": len(all_bits), "pad_bits": pad, "bytes_packed": len(packed)}
    stem = re.sub(r"[^A-Za-z0-9_.-]+", "_", nome)
    json.dump(meta, open(os.path.join(outdir, stem + ".chip.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(outdir, stem + ".chip.ascii.txt"), "w").write(chip_ascii(f"CHIP {nivel.upper()} {nome}", sha, grade))
    open(os.path.join(outdir, stem + ".chip.bin"), "wb").write(packed)
    open(os.path.join(outdir, stem + ".chip.bits.txt"), "w").write(
        "\n".join(all_bits[i:i+64] for i in range(0, len(all_bits), 64)) + "\n")
    meta["arquivos_chip"] = [stem + s for s in (".chip.json", ".chip.ascii.txt", ".chip.bin", ".chip.bits.txt")]
    return meta

def main():
    passos = []
    indice = {"metalux": "chips metadados ASCII+binário reutilizáveis",
              "definicao_nephesh": "2026-12-31 03:00 -03 arquivo→passo→grupos de pastas→módulos",
              "data": datetime.now(timezone.utc).astimezone().isoformat(),
              "arquivos": [], "grupos": [], "modulos": []}
    for grupo, files in GRUPOS.items():
        membros_grupo = []
        for f in files:  # passo: arquivo por arquivo com motor_delta.py
            nome = re.sub(r"[^A-Za-z0-9_.-]+", "_", os.path.basename(f))
            out = os.path.join(BASE, "rodagem", grupo, nome)
            os.makedirs(out, exist_ok=True)
            r = subprocess.run([sys.executable, MOTOR, f, "--out", out], capture_output=True, text=True)
            passos.append({"grupo": grupo, "arquivo": f, "exit": r.returncode, "stdout": r.stdout.strip()[-200:]})
            docs = json.load(open(os.path.join(out, "indice_delta.json")))
            d = docs[0]
            tri = os.path.join(d["pasta"], "state", "m4_sci_art.tri.txt")
            d["grade_tri"] = open(tri).read() if os.path.exists(tri) else ""
            chip = make_chip("arquivo", nome, [d], os.path.join(BASE, "chips", "arquivos"))
            indice["arquivos"].append(chip); membros_grupo.append(d)
        gchip = make_chip("grupo_pasta", grupo, membros_grupo, os.path.join(BASE, "chips", "grupos"))
        indice["grupos"].append(gchip)
    # módulo: Metalux inteiro (todos os grupos)
    todos = [{"nome": c["nome"], "sha256": c["sha256_chip"], "deltas": c["deltas"], "bytes": c["bytes_total"]}
             for c in indice["grupos"]]
    indice["modulos"].append(make_chip("modulo", "METALUX", todos, os.path.join(BASE, "chips", "modulos")))
    indice["passos"] = passos
    json.dump(indice, open(os.path.join(BASE, "indice_metalux.json"), "w"), ensure_ascii=False, indent=1)
    # relatório HTML com spans delta (ids únicos)
    seen = {}
    def span(n):
        seen[n] = seen.get(n, 0) + 1
        sid = f"delta-{n}" if seen[n] == 1 else f"delta-{n}-{seen[n]}"
        return f'<span class="delta-citacao delta-estado" id="{sid}" data-delta="{n}">∆{str(n).translate(SUP)}</span>'
    rows = ""
    for c in indice["arquivos"] + indice["grupos"] + indice["modulos"]:
        rows += (f"<tr><td>{c['nivel']}</td><td>{html.escape(c['nome'])}</td>"
                 f"<td><code>{c['sha256_chip'][:16]}…</code></td><td>{c['bytes_total']}</td>"
                 f"<td>{' '.join(span(n) for n in c['deltas'])}</td>"
                 f"<td>{c['binario']['total_bits']} bits</td></tr>")
    page = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Metalux — Chips</title>
<style>body{{background:#0b0b12;color:#eee;font-family:system-ui;margin:16px}}
.delta-citacao{{color:#ffd76a;border:1px solid #ffd76a55;border-radius:999px;padding:2px 8px;margin:2px;display:inline-block}}
table{{border-collapse:collapse;font-size:13px}}td,th{{border:1px solid #444;padding:6px;word-break:break-all}}</style></head>
<body><h1>Metalux — Chips Metadados</h1>
<p>Arquivo por arquivo → passo por passo → grupos de pastas → módulos. Chips em JSON + arte ASCII + binário, reutilizáveis como metadados.</p>
<p>VERDADE × INTEGRAR ÷ ∆ = ∞ · 3×6×9×7=1134 · {indice['data']}</p>
<table><tr><th>Nível</th><th>Nome</th><th>sha256 chip</th><th>Bytes</th><th>∆ estados</th><th>Binário</th></tr>{rows}</table>
<footer>Relatório do Aion: append only, local, nada publicado. Original preservado.</footer></body></html>"""
    open(os.path.join(BASE, "relatorio_metalux.html"), "w").write(page)
    print(json.dumps({"arquivos": len(indice["arquivos"]), "grupos": len(indice["grupos"]),
                      "modulos": len(indice["modulos"]), "passos_ok": all(p["exit"] == 0 for p in passos),
                      "spans": sum(seen.values()), "deltas_unicos": len(seen)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
