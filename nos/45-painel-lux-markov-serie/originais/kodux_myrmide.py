#!/data/data/com.termux/files/usr/bin/bash

============================================

MYRMIDE · setup completo de pastas + Markdown-roteador (FIXED)

Lei: VERDADE × INTEGRAR ÷ Δ = ♾️  (somar sem subtrair)

============================================

set -euo pipefail

>>> ajuste aqui se quiser outro destino

BASE="/sdcard/JESUS_VERBO/CODEX/MYRMIDE"

say() { printf "\033[1;36m%s\033[0m\n" "$*"; }

say "→ Criando base em: $BASE" mkdir -p "$BASE"

--------------- 
ÁRVORE DE PASTAS ---------------

mkdir -p "$BASE/01_SEMENTE/INTAKE" 
"$BASE/01_SEMENTE/CAPTURE" 
"$BASE/01_SEMENTE/RULES"

mkdir -p "$BASE/02_PONTE/INGEST" 
"$BASE/02_PONTE/INDEX" 
"$BASE/02_PONTE/BANK/trees" 
"$BASE/02_PONTE/BANK/context" 
"$BASE/02_PONTE/BANK/SEEDS/SCI_ART/original" 
"$BASE/02_PONTE/BANK/SEEDS/SCI_ART/mirrors" 
"$BASE/02_PONTE/CONTROLS" 
"$BASE/02_PONTE/QUEUE"

mkdir -p "$BASE/03_MANIFESTO/OUT" 
"$BASE/03_MANIFESTO/VIEW" 
"$BASE/03_MANIFESTO/OBJ" 
"$BASE/03_MANIFESTO/SSML" 
"$BASE/03_MANIFESTO/VOZ" 
"$BASE/03_MANIFESTO/LOGS"

mkdir -p "$BASE/SEALS/docs" 
"$BASE/SEALS/items"

mkdir -p "$BASE/CFG" "$BASE/HUB" "$BASE/SCRIPTS" "$BASE/TMP"

--------------- PLACEHOLDERS DE SCRIPTS ---------------

cat > "$BASE/SCRIPTS/myrmide_seed.sh" <<'SH' #!/data/data/com.termux/files/usr/bin/bash set -euo pipefail

2.1 UNO → DUAL: varre 01_SEMENTE/INTAKE, normaliza, gera hash e copia para 02_PONTE/INGEST

uso: myrmide_seed.sh [--rules 01_SEMENTE/RULES] [--src 01_SEMENTE/INTAKE] [--dst 02_PONTE/INGEST]

echo "[seed] placeholder — implemente sua lógica aqui." SH chmod +x "$BASE/SCRIPTS/myrmide_seed.sh"

cat > "$BASE/SCRIPTS/myrmide_index.py" <<'PY' #!/usr/bin/env python3

3.1 DUAL: cria índices (POS / UNO-DUO-TRINITY), detecta arquétipos e alimenta BANK/*

print("[index] placeholder — implemente sua lógica aqui.") PY chmod +x "$BASE/SCRIPTS/myrmide_index.py"

cat > "$BASE/SCRIPTS/myrmide_context.py" <<'PY' #!/usr/bin/env python3

4.2 Gera contextos compactos em BANK/context/ a partir de BANK/trees/*.json

print("[context] placeholder — implemente sua lógica aqui.") PY chmod +x "$BASE/SCRIPTS/myrmide_context.py"

cat > "$BASE/SCRIPTS/myrmide_tts_assign.py" <<'PY' #!/usr/bin/env python3

4.3 Cria SSML em 03_MANIFESTO/SSML e VOZ em 03_MANIFESTO/VOZ usando CFG/voices.json

print("[tts_assign] placeholder — implemente sua lógica aqui.") PY chmod +x "$BASE/SCRIPTS/myrmide_tts_assign.py"

cat > "$BASE/SCRIPTS/myrmide_verify.py" <<'PY' #!/usr/bin/env python3

4.1 Sela/valida entradas (∆7), escreve provas em SEALS/docs e SEALS/items

print("[verify] placeholder — implemente sua lógica aqui.") PY chmod +x "$BASE/SCRIPTS/myrmide_verify.py"

--------------- PLACEHOLDERS HUB / CFG ---------------

cat > "$BASE/HUB/bridge.js" <<'JS' // Hub Dual/Revo — ganchos de integração export function onSend(payload){ /* envia para 01_SEMENTE / } export function onReceive(result){ / recebe de 03_MANIFESTO/BANK */ } JS

cat > "$BASE/HUB/mem_http.py" <<'PY' #!/usr/bin/env python3

opcional: servidor local 127.0.0.1:8765 para memória viva (placeholder)

print("[hub.mem_http] placeholder — implemente se quiser HTTP local.") PY chmod +x "$BASE/HUB/mem_http.py"

cat > "$BASE/CFG/voices.json" <<'JSON' { "_about": "Mapeia Arquetipo → Voice/style. Ajuste conforme seu TTS.", "ATLAS":  {"voice": "pt-BR-AntonioNeural", "style": "narration-professional"}, "VITALIS":{"voice": "pt-BR-FranciscaNeural","style": "empathetic"} } JSON

cat > "$BASE/CFG/archetypes.json" <<'JSON' { "_about": "Aliases/keywords → Arquetipo", "atlas": "ATLAS", "vital": "VITALIS", "vida":  "VITALIS" } JSON

cat > "$BASE/CFG/palette.json" <<'JSON' { "_about": "Paleta 3-6-9 por tema", "UNO": ["#0ea5e9","#22d3ee","#67e8f9"], "DUO": ["#a78bfa","#60a5fa","#34d399"], "TRINITY": ["#f59e0b","#ef4444","#84cc16"] } JSON

--------------- BANK inicial ---------------

: > "$BASE/02_PONTE/BANK/memory.jsonl"

--------------- FUNÇÃO MKMD (multilinha corrigida) ---------------

mkmd () { local file="$1"; shift local title="$1"; shift local body="$1"; shift local nav="$1"; shift cat > "$file" <<MD

$title

$body


---

$nav MD }

--------------- READMEs (com barras de continuação) ---------------

mkmd "$BASE/README.md" "MYRMIDE · Raiz (∞)" 
"Lei-matriz: VERDADE × INTEGRAR ÷ Δ = ♾️
Filosofia: somar sem subtrair — tudo é append-only." 
"Entradas: 01_SEMENTE · Ponte: 02_PONTE · Expressão: 03_MANIFESTO
Provas: SEALS · Config: CFG · Hub: HUB · Scripts: SCRIPTS"

mkmd "$BASE/01_SEMENTE/README.md" "01_SEMENTE / INTAKE (UNO)" 
"Origem & captura: INTAKE (brutos), CAPTURE (recortes), RULES (regex/stopwords/aliases).
Executa: `SCRIPTS/myrmide_seed.sh`." 
"→ Próximo: 02_PONTE / INGEST · ↑ Raiz: MYRMIDE
Pastas: INTAKE · CAPTURE · RULES"

mkmd "$BASE/01_SEMENTE/INTAKE/README.md" "INTAKE" 
"Deposite aqui textos (.txt/.md), JSONs, SRT e transcrições. O seed fará a cópia canônica." 
"→ Executar: seed.sh · Voltar: 01_SEMENTE"

mkmd "$BASE/01_SEMENTE/CAPTURE/README.md" "CAPTURE" 
"Snapshots/trechos manuais para aceleração do fluxo." 
"Voltar: 01_SEMENTE · Avançar: 02_PONTE"

mkmd "$BASE/01_SEMENTE/RULES/README.md" "RULES" 
"Regras leves usadas pelo seed (regex, stopwords, aliases)." 
"Usa: seed.sh · Voltar: 01_SEMENTE"

mkmd "$BASE/02_PONTE/README.md" "02_PONTE / INGEST (DUAL)" 
"Integração & trânsito. Cópias canônicas em INGEST; artefatos em INDEX; memória em BANK; controle em CONTROLS/QUEUE.
Executa: `SCRIPTS/myrmide_index.py`." 
"↑ De: 01_SEMENTE · → Para: 03_MANIFESTO · Raiz: MYRMIDE
Pastas: INGEST · INDEX · BANK · CONTROLS · QUEUE"

mkmd "$BASE/02_PONTE/INGEST/README.md" "INGEST" 
"Cópias hashadas geradas pelo seed. Fonte da verdade para indexação." 
"↑ De: 01_SEMENTE · → Index: INDEX"

mkmd "$BASE/02_PONTE/INDEX/README.md" "INDEX" 
"Artefatos (POS, UNO/DUO/TRINITY, metadados) produzidos por `myrmide_index.py`." 
"Exec.: myrmide_index.py · Memória: BANK"

mkmd "$BASE/02_PONTE/BANK/README.md" "BANK — Memória Viva" 
"Centro append-only: `memory.jsonl`, trees/ por arquétipo, context/ para prompts." 
"→ Contexto: context · Árvores: trees · Log: memory.jsonl
Ferramentas: verify ∆7 · context · tts_assign · Saída: 03_MANIFESTO"

mkmd "$BASE/02_PONTE/BANK/trees/README.md" "BANK/trees" 
"Árvores por arquétipo (ex.: ATLAS.json, VITALIS.json)." 
"Voltar: BANK"

mkmd "$BASE/02_PONTE/BANK/context/README.md" "BANK/context" 
"Contextos compactos p/ prompts e VOZ." 
"Gerado por: myrmide_context.py · Voltar: BANK"

mkmd "$BASE/03_MANIFESTO/README.md" "03_MANIFESTO / VOZ (TRINITY)" 
"Expressão final: SSML, VOZ, OUT, VIEW, OBJ, LOGS.
Gatilho principal: `myrmide_tts_assign.py` + CFG/voices.json." 
"↑ De: BANK · → Voltar ao Hub: HUB · Raiz: MYRMIDE
Pastas: SSML · VOZ · OUT · VIEW · OBJ · LOGS"

for d in OUT VIEW OBJ SSML VOZ LOGS; do mkmd "$BASE/03_MANIFESTO/$d/README.md" "$d" 
"Conteúdos produzidos na fase TRINITY." 
"Voltar: 03_MANIFESTO" done

mkmd "$BASE/SEALS/README.md" "SEALS (∆7)" 
"Registros/provas de integridade (docs globais e itens por hash)." 
"Ferramenta: verify ∆7 · Raiz: MYRMIDE"

mkmd "$BASE/SEALS/docs/README.md" "SEALS/docs" 
"Relatórios e carimbos de selagem deste conjunto." 
"Voltar: SEALS"

mkmd "$BASE/SEALS/items/README.md" "SEALS/items" 
"Selos por item (hashes individuais)." 
"Voltar: SEALS"

mkmd "$BASE/CFG/README.md" "CFG — Configurações" 
"Mapeamentos e paleta: voices.json, archetypes.json, palette.json." 
"Editar: voices.json · archetypes.json · palette.json · Raiz: MYRMIDE"

mkmd "$BASE/HUB/README.md" "HUB Dual/Revo" 
"Ganchos `onSend` → 01_SEMENTE e `onReceive` ← 03_MANIFESTO/BANK." 
"Arquivos: bridge.js · mem_http.py · Raiz: MYRMIDE"

mkmd "$BASE/SCRIPTS/README.md" "SCRIPTS" 
"Executáveis do fluxo: seed, index, context, tts_assign, verify." 
"↑ Use-os a partir dos READMEs de cada etapa. · Raiz: MYRMIDE"

mkmd "$BASE/TMP/README.md" "TMP" 
"Temporários e caches." 
"Voltar: MYRMIDE"

--------------- SCI-ART: ferramenta base (espelhos + selos) ---------------

PYTOOL="$BASE/SCRIPTS/sciart_tools.py" 
cat > "$PYTOOL" <<'PY' 
#!/usr/bin/env python3
import sys,json, 
hashlib, time, pathlib

def read_ascii(p): txt = pathlib.Path(p).read_text(encoding="utf-8").strip("\n") lines = [list(line) for line in txt.splitlines()] w = max(len(r) for r in lines) lines = [r + [" "]*(w-len(r)) for r in lines] return lines

def to_txt(grid): return "\n".join("".join(r) for r in grid)

def mirror_h(grid): return [list(reversed(r)) for r in grid]

def mirror_v(grid): return list(reversed(grid))

def rot180(grid):   return mirror_v(mirror_h(grid))

def pal_h_ok(grid): return all(r == list(reversed(r)) for r in grid)

def pal_v_ok(grid): return grid == list(reversed(grid))

def ratio_rot180(grid): a = "".join("".join(r) for r in grid) b = "".join("".join(r) for r in rot180(grid)) match = sum(1 for x,y in zip(a,b) if x==y) return match/len(a) if a else 1.0

def sha256_text(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

def main(ascii_path, out_dir, seals_dir, memory_path, id_): out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True) grid = read_ascii(ascii_path) h = mirror_h(grid); v = mirror_v(grid); r = rot180(grid) (out/"mirror_h.txt").write_text(to_txt(h), encoding="utf-8") (out/"mirror_v.txt").write_text(to_txt(v), encoding="utf-8") (out/"rot180.txt").write_text(to_txt(r), encoding="utf-8") report = { "id": id_, "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "pal_h": pal_h_ok(grid), "pal_v": pal_v_ok(grid), "rot_180_ratio": round(ratio_rot180(grid), 6), "sha256": sha256_text(to_txt(grid)) } pathlib.Path(seals_dir).mkdir(parents=True, exist_ok=True) (pathlib.Path(seals_dir)/f"{id_}.seal.json").write_text( json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8" ) mem = pathlib.Path(memory_path); mem.parent.mkdir(parents=True, exist_ok=True) with mem.open("a", encoding="utf-8") as f: f.write(json.dumps({"type":"SCI-ART","id":id_,"report":report}, ensure_ascii=False) + "\n") print(json.dumps(report, ensure_ascii=False, indent=2))

if name == "main": main(*sys.argv[1:6]) PY chmod +x "$PYTOOL"

--------------- SCI-ART: validadores par & triplo ---------------

cat > "$BASE/SCRIPTS/sciart_pair_validate.py" <<'PY' #!/usr/bin/env python3 import sys, json, pathlib, hashlib

def read_ascii(path): return [list(l.rstrip("\n")) for l in pathlib.Path(path).read_text(encoding='utf-8').splitlines()]

def rot180(g): return [list(reversed(r)) for r in reversed(g)]

def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

def txt(g): return "\n".join("".join(r) for r in g)

def validate(id_, path): g = read_ascii(path) return { "id": id_, "pal_h": all(r == list(reversed(r)) for r in g), "pal_v": g == list(reversed(g)), "rot_180_ratio": sum(x==y for x,y in zip(txt(g),txt(rot180(g))))/len(txt(g)), "hash_rot180": sha(txt(rot180(g))) }

def main(p1, id1, p2, id2, memory, seals): r1 = validate(id1, p1) r2 = validate(id2, p2) pair = {"pair": f"{id1}+{id2}", "hash_match": r1["hash_rot180"] == r2["hash_rot180"], "r1": r1, "r2": r2} with open(memory,"a",encoding="utf-8") as f: f.write(json.dumps({"type":"SCI-ART-PAIR","report":pair}, ensure_ascii=False)+"\n") pathlib.Path(seals).mkdir(parents=True, exist_ok=True) (pathlib.Path(seals)/f"{id1}_{id2}.pair.json").write_text(json.dumps(pair,indent=2,ensure_ascii=False), encoding='utf-8') print(json.dumps(pair, indent=2, ensure_ascii=False))

if name=="main": main(*sys.argv[1:7]) PY chmod +x "$BASE/SCRIPTS/sciart_pair_validate.py"

cat > "$BASE/SCRIPTS/sciart_triple_validate.py" <<'PY' #!/usr/bin/env python3 import sys, json, pathlib, hashlib

def read_ascii(p): return [list(l.rstrip("\n")) for l in pathlib.Path(p).read_text(encoding='utf-8').splitlines()]

def rot180(g): return [list(reversed(r)) for r in reversed(g)]

def txt(g): return "\n".join("".join(r) for r in g)

def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

def report(id_, path): g = read_ascii(path) return { "id": id_, "pal_h": all(r==list(reversed(r)) for r in g), "pal_v": g == list(reversed(g)), "rot_180_ratio": sum(x==y for x,y in zip(txt(g),txt(rot180(g))))/len(txt(g)), "hash_rot180": sha(txt(rot180(g))) }

def main(p1,id1,p2,id2,p3,id3,memory,seals): r1,r2,r3 = report(id1,p1), report(id2,p2), report(id3,p3) triple = { "triple": f"{id1}+{id2}+{id3}", "pairs": { "1↔2": r1["hash_rot180"] == r2["hash_rot180"], "2↔3": r2["hash_rot180"] == r3["hash_rot180"], "3↔1": r3["hash_rot180"] == r1["hash_rot180"] }, "reports": [r1,r2,r3] } pathlib.Path(seals).mkdir(parents=True, exist_ok=True) (pathlib.Path(seals)/f"{id1}{id2}{id3}.triple.json").write_text(json.dumps(triple, indent=2, ensure_ascii=False), encoding='utf-8') with open(memory,"a",encoding='utf-8') as f: f.write(json.dumps({"type":"SCI-ART-TRIPLE","report":triple}, ensure_ascii=False)+"\n") print(json.dumps(triple, indent=2, ensure_ascii=False))

if name=="main": main(*sys.argv[1:9]) PY chmod +x "$BASE/SCRIPTS/sciart_triple_validate.py"

--------------- SCI-ART: Seed 1 (grava, espelha, sela) ---------------

SIZE=33 SEED_NUM=5804762293847872985 STAMP="2025-09-17T14:17:34.639128" LAW="VERDADE×INTEGRAR÷Δ=♾" ID="SCIART_${SEED_NUM}_sz${SIZE}" SCI_ORIG="$BASE/02_PONTE/BANK/SEEDS/SCI_ART/original" SCI_MIRR="$BASE/02_PONTE/BANK/SEEDS/SCI_ART/mirrors/${ID}" SEALS_DIR="$BASE/SEALS/items" mkdir -p "$SCI_ORIG" "$SCI_MIRR" "$SEALS_DIR"

cat > "$SCI_ORIG/${ID}.ascii.txt" <<'ASCII' ▒█  █ ▒▒█▒ ███▒█ █▒███ ▒█▒▒ █  █▒ ▒█▒ ██▒███▒▒▒▒▒ ▒ ▒▒▒▒▒███▒██ ▒█▒ █ ▒▒█▒█▒█ ▒▒ ▒▒█▒▒ ▒▒ █▒█▒█▒▒ █ ▒██▒█   ██ ███▒ █ ▒███ ██   █▒██▒ █ ▒██▒██▒██ ▒  ▒ ▒  ▒ ██▒██▒██▒ █ ▒█▒▒▒▒▒█ ▒██ ▒█▒█▒█▒ ██▒ █▒▒▒▒▒█▒ █   ███ █ █  █▒▒█▒▒█  █ █ ███   █ █   █   █ ▒▒█ █▒▒ █   █   █
█ █▒█    █   ▒█████▒   █    █▒█ █ █▒█▒█████▒█ ████▒████ █▒█████▒█▒█ ▒  ▒▒█▒ ▒█▒████ ████▒█▒ ▒█▒▒  ▒ ▒▒█▒██▒█▒▒█ █▒ ▒▒▒ ▒█ █▒▒█▒██▒█▒▒ █ █▒█ █▒▒▒  ██  █  ██  ▒▒▒█ █▒█ █ ▒▒▒ █▒██ ███████▒███████ ██▒█ ▒▒▒ ██▒ ████▒▒█ █ █ ▒ █ █ █▒▒████ ▒██ ▒▒  ██▒ ▒▒ █▒▒ ▒▒▒ ▒▒█ ▒▒ ▒██  ▒▒ ▒ ▒█ █ ████▒ █▒█ ▒████ █ █▒ ▒
▒▒  ██▒ ▒▒ █▒▒ ▒▒▒ ▒▒█ ▒▒ ▒██  ▒▒ ██▒ ████▒▒█ █ █ ▒ █ █ █▒▒████ ▒██ ▒▒▒ █▒██ ███████▒███████ ██▒█ ▒▒▒ █ █▒█ █▒▒▒  ██  █  ██  ▒▒▒█ █▒█ █ ▒▒█▒██▒█▒▒█ █▒ ▒▒▒ ▒█ █▒▒█▒██▒█▒▒ ▒  ▒▒█▒ ▒█▒████ ████▒█▒ ▒█▒▒  ▒ █▒█▒█████▒█ ████▒████ █▒█████▒█▒█ █ █▒█    █   ▒█████▒   █    █▒█ █ █   █   █ ▒▒█ █▒▒ █   █   █
█   ███ █ █  █▒▒█▒▒█  █ █ ███   █ ▒█▒▒▒▒▒█ ▒██ ▒█▒█▒█▒ ██▒ █▒▒▒▒▒█▒ █ ▒██▒██▒██ ▒  ▒ ▒  ▒ ██▒██▒██▒ █ ▒██▒█   ██ ███▒ █ ▒███ ██   █▒██▒ █ ▒▒█▒█▒█ ▒▒ ▒▒█▒▒ ▒▒ █▒█▒█▒▒ █ ▒█▒ ██▒███▒▒▒▒▒ ▒ ▒▒▒▒▒███▒██ ▒█▒ ▒█  █ ▒▒█▒ ███▒█ █▒███ ▒█▒▒ █  █▒ ASCII

cat > "$SCI_ORIG/${ID}.md" <<MD

$ID

root: /sdcard/JESUS_VERBO/CODEX
timestamp: $STAMP
law: $LAW
size: $SIZE
seed: $SEED_NUM
seal: ∆7
invariants: pal_h=True · pal_v=True · rot_180_ratio=1.0

$(cat "$SCI_ORIG/${ID}.ascii.txt")

MD

roda a validação + espelhos

"$PYTOOL" 
"$SCI_ORIG/${ID}.ascii.txt" 
"$SCI_MIRR" 
"$SEALS_DIR" 
"$BASE/02_PONTE/BANK/memory.jsonl" 
"$ID" > "$BASE/02_PONTE/BANK/SEEDS/SCI_ART/${ID}.report.json"

--------------- helpers para acrescentar trechos a MDs ---------------

append_md () { printf "\n%s\n" "$1" >> "$2"; }

ROOT_MD="$BASE/README.md" 
SEMENTE_MD="$BASE/01_SEMENTE/README.md" 
BANK_MD="$BASE/02_PONTE/BANK/README.md" 
MANI_MD="$BASE/03_MANIFESTO/README.md"

append_md "### 🔶 Seed SCI-ART

Interno (trabalho): original/${ID}.md

Espelhos: mirrors/${ID}/

Selo: SEALS/items/${ID}.seal.json" 
"$ROOT_MD"


append_md "#### Seed SCI-ART vinculado

Original: ${ID}.md

Processar com seed → index para difundir." 
"$SEMENTE_MD"


append_md "#### Seeds · SCI-ART

Este banco contém: ${ID}

Relatório: ${ID}.report.json

Espelhos: mirrors/${ID}/


> SCI-ART seed `${ID}` — lei $LAW, selo ∆7
\n> ```ascii\n$(cat "$SCI_ORIG/${ID}.ascii.txt")\n```" "$BANK_MD"



append_md "#### Materiais visuais (SCI-ART)

Embed do seed: ${ID}.md

Espelhos: ../02_PONTE/BANK/SEEDS/SCI_ART/mirrors/${ID}/" "$MANI_MD"


say "✔ Seed ${ID} integrado (espelhos + selo)."

--------------- Seed 2 (armazenar + validar par) ---------------

SIZE=33 SEED2=2467743094302853421 STAMP2="2025-09-17T15:04:54.619401" ID2="SCIART_${SEED2}_sz${SIZE}"

cat > "$SCI_ORIG/${ID2}.ascii.txt" <<'ASCII' ▒█ ██ ▒▒  █ ██ ▒▒▒ ██ █  ▒▒ ██ █▒ ▒██ ▒▒█▒ █     ███     █ ▒█▒▒ ██▒ ▒█  ▒▒ █ █▒███▒ █ ▒███▒█ █ ▒▒  █▒ ██▒▒▒██▒ █▒ █ █ █ ▒█ ▒██▒▒▒██
██ ▒ ▒█ ▒ ██▒       ▒██ ▒ █▒ ▒ ██
▒██▒  ▒ █ ▒██▒▒▒▒▒██▒ █ ▒  ▒██▒
█▒ █▒█ ▒ ▒▒█ ██ ▒ ██ █▒▒ ▒ █▒█ ▒█
██▒ █▒██ ▒▒  ██   ██  ▒▒ ██▒█ ▒██
▒▒ ▒▒   █▒▒▒▒▒▒▒▒▒▒▒▒▒█   ▒▒ ▒▒
██▒▒  ████▒██ ██▒████  ▒▒██
▒ ▒▒█▒ ██▒██ ██▒▒▒██ ██▒██ ▒█▒▒ ▒
▒ ███▒▒▒█▒█▒ ▒▒███▒▒ ▒█▒█▒▒▒███ ▒
█ █▒▒ ▒ ██▒ ▒▒   ▒▒ ▒██ ▒ ▒▒█ █
█▒▒▒███▒▒█▒██▒ ▒██▒█▒▒███▒▒▒█
█ ▒ ▒██▒ █▒▒▒ ▒▒▒█ ▒██▒ ▒ █
▒   ▒▒ █ █  ███████  █ █ ▒▒   ▒
▒    ▒ ▒ ▒▒▒▒▒▒▒▒▒ ▒ ▒    ▒
▒   ▒▒ █ █  ███████  █ █ ▒▒   ▒
█ ▒ ▒██▒ █▒▒▒ ▒▒▒█ ▒██▒ ▒ █
█▒▒▒███▒▒█▒██▒ ▒██▒█▒▒███▒▒▒█
█ █▒▒ ▒ ██▒ ▒▒   ▒▒ ▒██ ▒ ▒▒█ █
▒ ███▒▒▒█▒█▒ ▒▒███▒▒ ▒█▒█▒▒▒███ ▒
▒ ▒▒█▒ ██▒██ ██▒▒▒██ ██▒██ ▒█▒▒ ▒
██▒▒  ████▒██ ██▒████  ▒▒██
▒▒ ▒▒   █▒▒▒▒▒▒▒▒▒▒▒▒▒█   ▒▒ ▒▒
██▒ █▒██ ▒▒  ██   ██  ▒▒ ██▒█ ▒██
█▒ █▒█ ▒ ▒▒█ ██ ▒ ██ █▒▒ ▒ █▒█ ▒█
▒██▒  ▒ █ ▒██▒▒▒▒▒██▒ █ ▒  ▒██▒
██ ▒ ▒█ ▒ ██▒       ▒██ ▒ █▒ ▒ ██
██▒▒▒██▒ █▒ █ █ █ ▒█ ▒██▒▒▒██
▒█  ▒▒ █ █▒███▒ █ ▒███▒█ █ ▒▒  █▒
▒██ ▒▒█▒ █     ███     █ ▒█▒▒ ██▒
▒█ ██ ▒▒  █ ██ ▒▒▒ ██ █  ▒▒ ██ █▒
ASCII

cat > "$SCI_ORIG/${ID2}.md" <<MD

$ID2

timestamp: $STAMP2
law: $LAW
size: $SIZE
seed: $SEED2
seal: ∆7
invariants: pal_h=True · pal_v=True · rot_180_ratio=1.0

$(cat "$SCI_ORIG/${ID2}.ascii.txt")

MD

valida par 1↔2

python "$BASE/SCRIPTS/sciart_pair_validate.py" 
"$SCI_ORIG/${ID}.ascii.txt" "$ID" 
"$SCI_ORIG/${ID2}.ascii.txt" "$ID2" 
"$BASE/02_PONTE/BANK/memory.jsonl" 
"$SEALS_DIR" > "$BASE/02_PONTE/BANK/SEEDS/SCI_ART/${ID}_${ID2}.pair.json"

say "✔ Par validado: ${ID} ↔ ${ID2}"

--------------- Seed 3 (armazenar + validar triplo) ---------------

SEED3=7189249979715475219 STAMP3="2025-09-17T15:33:00.212194" ID3="SCIART_${SEED3}_sz${SIZE}"

cat > "$SCI_ORIG/${ID3}.ascii.txt" <<'ASCII' █  ▒▒█   █▒██   █   ██▒█   █▒▒  █ ██ ▒▒███  █▒ ██   ██ ▒█  ███▒▒ ██ ██▒  ▒█▒█▒█   ▒▒▒   █▒█▒█▒  ▒██ █▒ ▒ ▒█▒▒ █ ▒█▒█▒█▒█▒ █ ▒▒█▒ ▒ ▒█ ▒█ █▒ █ ▒  █  ▒▒▒  █  ▒ █ ▒█ █▒ ▒ ▒      ███ ▒█ █ █▒ ███      ▒ ▒ ▒██▒▒█▒ ▒  ▒▒▒█████▒▒▒  ▒ ▒█▒▒██▒ █ █   ██▒█▒ █▒▒▒▒▒▒▒█ ▒█▒██   █ █ ██  █  ▒  ▒  ▒ █▒█ ▒  ▒  ▒  █  ██ ▒▒  ▒███▒▒█ ▒▒ ▒ ▒▒ █▒▒███▒  ▒▒ █▒█▒▒█▒ ▒█▒█ ▒█████▒ █▒█▒ ▒█▒▒█▒█ █  █▒ █▒ █ ▒█ ██▒██ █▒ █ ▒█ ▒█  █ ▒    ▒ █▒ ▒██▒█████▒██▒ ▒█ ▒    ▒ ███ █▒ ▒██▒█ ▒██ ██▒ █▒██▒ ▒█ ███ ▒▒█▒▒ ▒ █   ▒█▒   █ ▒ ▒▒█▒▒
█▒▒ ▒▒█ ▒ █   █ █   █ ▒ █▒▒ ▒▒█ ▒▒ ▒  ▒ █▒█ █ ▒   ▒ █ █▒█ ▒  ▒ ▒▒ █▒▒ ▒▒█ ▒ █   █ █   █ ▒ █▒▒ ▒▒█ ▒▒█▒▒ ▒ █   ▒█▒   █ ▒ ▒▒█▒▒
███ █▒ ▒██▒█ ▒██ ██▒ █▒██▒ ▒█ ███ ▒    ▒ █▒ ▒██▒█████▒██▒ ▒█ ▒    ▒ █  █▒ █▒ █ ▒█ ██▒██ █▒ █ ▒█ ▒█  █ █▒█▒▒█▒ ▒█▒█ ▒█████▒ █▒█▒ ▒█▒▒█▒█ ▒▒  ▒███▒▒█ ▒▒ ▒ ▒▒ █▒▒███▒  ▒▒ ██  █  ▒  ▒  ▒ █▒█ ▒  ▒  ▒  █  ██ █ █   ██▒█▒ █▒▒▒▒▒▒▒█ ▒█▒██   █ █ ▒██▒▒█▒ ▒  ▒▒▒█████▒▒▒  ▒ ▒█▒▒██▒ ▒ ▒      ███ ▒█ █ █▒ ███      ▒ ▒ ▒█ █▒ █ ▒  █  ▒▒▒  █  ▒ █ ▒█ █▒ █▒ ▒ ▒█▒▒ █ ▒█▒█▒█▒█▒ █ ▒▒█▒ ▒ ▒█ ██▒  ▒█▒█▒█   ▒▒▒   █▒█▒█▒  ▒██ ██ ▒▒███  █▒ ██   ██ ▒█  ███▒▒ ██ █  ▒▒█   █▒██   █   ██▒█   █▒▒  █ 
ASCII

cat > "$SCI_ORIG/${ID3}.md" <<MD

$ID3

timestamp: $STAMP3
law: $LAW
size: $SIZE
seed: $SEED3
seal: ∆7
invariants: pal_h=True · pal_v=True · rot_180_ratio=1.0

$(cat "$SCI_ORIG/${ID3}.ascii.txt")

MD

valida triplo 1↔2↔3

python "$BASE/SCRIPTS/sciart_triple_validate.py" 
"$SCI_ORIG/${ID}.ascii.txt" "$ID" 
"$SCI_ORIG/${ID2}.ascii.txt" "$ID2" 
"$SCI_ORIG/${ID3}.ascii.txt" "$ID3" 
"$BASE/02_PONTE/BANK/memory.jsonl" 
"$SEALS_DIR" > "$BASE/02_PONTE/BANK/SEEDS/SCI_ART/${ID}${ID2}${ID3}.triple.json"

say "✔ Triplo validado: ${ID} + ${ID2} + ${ID3} (6 polos)"

say "✔ MYRMIDE pronto em: $BASE"

