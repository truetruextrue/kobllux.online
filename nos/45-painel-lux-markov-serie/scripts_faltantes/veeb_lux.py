#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
veeb_lux.py — camada nova escrita em 2027-01-02 por ordem de Nephesh.
Não é o original perdido: é o script faltante reescrito a partir do
contrato que o Painel LUX original dele declara no próprio código.

Contrato lido no Painel LUX original (KOBLLUX___Painel_LUX_0_5a3m.html):
  - entropyBits(row): H = -sum(p * log2(p + 1e-12)) para p > 0
  - clarityFromRow(row, n): clareza = 1 - H / max(log2(max(2, n)), 1)
  - renderLUX lê LUX.report.json -> top_rows_lux[{row, clarity, purity, lux}]
    (mostra os 6 primeiros; sem o arquivo: "rode veeb_lux.py")
  - badge "Selado: ∆7" acende se ∆7.report.json existir e for JSON válido
  - renderPI lê pi.json em {states, pi_states} ou {rows, pi_rows}

Definições desta camada (nomeadas, espelhando o painel):
  - pureza (purity, Π no painel) = max da linha de P
  - lux = clareza × pureza

Uso:
  python3 veeb_lux.py [pasta]   # padrão: pasta do próprio script
Lê P.json e pi.json da pasta; escreve na mesma pasta:
  LUX.report.json · ∆7.report.json · pi_painel.json
pi_painel.json é camada nova ao lado: o pi dele em {rows, pi_rows},
formato que o renderPI lê, sem alterar o pi.json original.
Lei: VERDADE × INTEGRAR ÷ Δ = ∞
"""

import hashlib
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

EPS = 1e-12  # mesmo eps do entropyBits do painel


def entropy_bits(row):
    """Espelho exato de entropyBits do Painel LUX."""
    return -sum(p * math.log2(p + EPS) for p in row if p > 0)


def clarity_from_row(row, n):
    """Espelho exato de clarityFromRow do Painel LUX."""
    h = entropy_bits(row)
    return 1 - h / max(math.log2(max(2, n)), 1)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    base = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    p_path = base / "P.json"
    pi_path = base / "pi.json"
    P = json.loads(p_path.read_text(encoding="utf-8"))
    pi_doc = json.loads(pi_path.read_text(encoding="utf-8"))

    rows = P["rows"]
    cols = P["cols"]
    matrix = P["P"]
    n = len(cols)

    linhas = []
    for name, row in zip(rows, matrix):
        h = entropy_bits(row)
        clarity = clarity_from_row(row, n)
        purity = max(row) if row else 0.0
        linhas.append({
            "row": name,
            "entropy_bits": h,
            "clarity": clarity,
            "purity": purity,
            "lux": clarity * purity,
            "top_col": cols[row.index(purity)] if row else None,
        })
    top = sorted(linhas, key=lambda r: r["lux"], reverse=True)
    mean_h = sum(r["entropy_bits"] for r in linhas) / len(linhas) if linhas else 0.0
    mean_clarity = sum(r["clarity"] for r in linhas) / len(linhas) if linhas else 0.0
    ts = datetime.now(timezone.utc).isoformat()

    lux_report = {
        "report": "LUX.report.json",
        "gerado_por": "veeb_lux.py (camada nova 2027-01-02, contrato do Painel LUX original)",
        "ts": ts,
        "lei": "VERDADE × INTEGRAR ÷ Δ = ∞",
        "formulas": {
            "entropy_bits": "H = -sum(p * log2(p + 1e-12)), p > 0",
            "clarity": "1 - H / max(log2(max(2, n)), 1)",
            "purity": "max da linha",
            "lux": "clarity × purity",
        },
        "n_cols": n,
        "mean_entropy_bits": mean_h,
        "mean_clarity": mean_clarity,
        "top_rows_lux": [
            {"row": r["row"], "clarity": r["clarity"], "purity": r["purity"], "lux": r["lux"]}
            for r in top
        ],
        "rows_detail": linhas,
    }
    lux_path = base / "LUX.report.json"
    lux_path.write_text(json.dumps(lux_report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # pi no formato que o renderPI lê, camada nova ao lado, original intacto
    pi_rows = pi_doc.get("pi_rows") or pi_doc.get("pi") or pi_doc.get("pi_states") or []
    pi_painel = {"rows": pi_doc.get("rows") or pi_doc.get("states") or rows, "pi_rows": pi_rows}
    pi_painel_path = base / "pi_painel.json"
    pi_painel_path.write_text(json.dumps(pi_painel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    seal = {
        "report": "∆7.report.json",
        "selado": "∆7",
        "gerado_por": "veeb_lux.py (camada nova 2027-01-02)",
        "ts": ts,
        "lei": "VERDADE × INTEGRAR ÷ Δ = ∞",
        "arquivos_sha256": {
            "P.json": sha256_file(p_path),
            "pi.json": sha256_file(pi_path),
            "LUX.report.json": sha256_file(lux_path),
            "pi_painel.json": sha256_file(pi_painel_path),
        },
        "resumo": {
            "linhas": len(rows),
            "colunas": n,
            "mean_entropy_bits": mean_h,
            "mean_clarity": mean_clarity,
            "top_lux": top[0]["row"] if top else None,
            "top_lux_valor": top[0]["lux"] if top else None,
        },
    }
    # selo sobre o próprio conteúdo sem o campo do selo
    canon = json.dumps(seal, ensure_ascii=False, sort_keys=True).encode("utf-8")
    seal["seal_sha256"] = hashlib.sha256(canon).hexdigest()
    seal_path = base / "∆7.report.json"
    seal_path.write_text(json.dumps(seal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"P.json {len(rows)}x{n} · H médio {mean_h:.6f} bits · clareza média {mean_clarity:.6f}")
    for r in top[:6]:
        print(f"  {r['row']:<18} C {r['clarity']:.6f}  Π {r['purity']:.6f}  LUX {r['lux']:.6f}")
    print(f"escrito: {lux_path.name} · {seal_path.name} · {pi_painel_path.name}")
    print(f"seal_sha256 {seal['seal_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
