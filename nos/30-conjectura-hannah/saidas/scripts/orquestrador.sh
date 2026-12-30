#!/usr/bin/env bash
set -euo pipefail
ROOT="${KOBLLUX_ROOT:-/sdcard/JESUS_VERBO/CODEX}"
SCRIPTS="$ROOT/scripts"
STATE="$ROOT/state"
CARDS="$ROOT/cards"
LOG="$ROOT/logs/kobllux_activation.log"
mkdir -p "$STATE" "$CARDS" "$(dirname "$LOG")"

now(){ date +"%Y-%m-%dT%H:%M:%S%z"; }

# Normaliza CRLF (não falha se sed -i indisponível)
norm(){ sed -i 's/\r$//' "$1" 2>/dev/null || true; }

echo "[$(now)] ESPELHO•MOTORES • start M1→M2→M3" | tee -a "$LOG"


IN="$STATE/espelho_input.txt"
[ -f "$IN" ] || IN="$STATE/espelho_input.md"

# Gera versão-espelho (reverso por linha) para os motores
MIR="$STATE/espelho_input.mirror.txt"
python - "$IN" "$MIR" <<'PY'
import sys
src = open(sys.argv[1], 'r', encoding='utf-8', errors='ignore').read() if len(sys.argv)>1 else ""
rev = "\n".join(line[::-1] for line in src.splitlines())
open(sys.argv[2], 'w', encoding='utf-8').write(rev)
print("[KOBLLUX] mirror ok ->", sys.argv[2])
PY

# M1 — caracteres/mesa/média
norm "$SCRIPTS/m1_chars.py"
python "$SCRIPTS/m1_chars.py" --root "$ROOT" --direct "$IN" --mirror "$MIR"

# M2 — linguagem (usa saída do M1)
norm "$SCRIPTS/m2_lang.py"
python "$SCRIPTS/m2_lang.py" --root "$ROOT" --direct "$IN" --mirror "$MIR" \
  --m1 "$STATE/m1_chars_report.json"

# M3 — símbolo (usa M1 e M2)
norm "$SCRIPTS/m3_symbol.py"
python "$SCRIPTS/m3_symbol.py" --root "$ROOT" --direct "$IN" --mirror "$MIR" \
  --m1 "$STATE/m1_chars_report.json" --m2 "$STATE/m2_lang_report.json"


# M4 — fractal + arte SCI (usa M1/M2/M3)
norm "$SCRIPTS/m4_fractal.py"
python "$SCRIPTS/m4_fractal.py" --root "$ROOT" \
  --direct "$IN" --mirror "$MIR" \
  --m1 "$STATE/m1_chars_report.json" \
  --m2 "$STATE/m2_lang_report.json" \
  --m3 "$STATE/m3_symbol_report.json" \
  --size 33 --base 3


echo "[$(now)] ESPELHO•MOTORES • SEALED (∆7) • reports em $STATE" | tee -a "$LOG"
echo "[KOBLLUX] OK → M1/M2/M3/M4 selados"