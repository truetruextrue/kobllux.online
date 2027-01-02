# Scripts dos repositórios rodados sobre ERAS_HORAS_FORMAS — embasamento

**Data:** 2027-01-02 · **Ordem:** Nephesh 06:12 -03 — usar scripts já prontos dos repositórios (escaneamento/catalogamento), não fazer do zero; rodar no ambiente apropriado.
**Base:** ERAS_HORAS_FORMAS 535/654 publicada; gap nomeado 119 arquivos das pastas `Artifacts/` (upload manual dele, ~200 MB média, terceira ~500 MB).
**Método:** código lido antes de rodar; execução só em cópia isolada (`escopo/` local); dry-run primeiro onde o script oferece; nenhum original alterado; nenhum renomeador destrutivo; sem workflow novo/disparo; denso Nó 38 intocado.

## Afirmações ancoradas

1. **cadial_scan.py** (`JESUS_VERB-/cadial_scan.py`, 10.488 B, sha256 `4152456a…12fb`, régua própria KODUX 0x01 432 Hz) — dry-run sem exportar e depois `--exportar`, exit 0: **539 nós, 14.247.957 B (13,59 MB), 0 erros**; por tipo HTML 359, JSON 169, Texto 7, Markdown 3, Python 1. Os 539 = 535 da base + 3 marcadores `AGUARDANDO_UPLOAD_MANUAL.md` + 1 cópia do `kobllux_readme_generator.py` no escopo. Arquétipos por nome no caminho: atlas 2, nova 4, pulse 1, lumine 2, aion 1. Saída: `saida/CODEX_SCAN_cadial.json` + `saida/SCAN_REPORT_cadial.md`.
2. **kobllux_root_scanner_E91.py** (`JESUS_VERB-/`, 7.368 B, sha256 `5d3c741b…9689`) — `--alvo` escopo, `--no-net`, exit 0: **562 nós** (539 arquivos + 23 pastas), **0 ocultos, nível máximo 3**, selo sha256 `10e6c0c3089987cd98b8497bee5429bcf52e4966896728ea360c020b19d1c31f`. Classificação por padrão de nome (régua do script): Pulse 256, Rhea 134, Atlas 71, Lumine 40, Vitalis 37, Artemis 9, Aion 5, Nova 4, Serena 3, Kaos 2, Genus 1. Limite nomeado: boot de rede não rodou (`--no-net`), URLs não conferidas ao vivo nesta rodada.
3. **kobllux_readme_generator.py** (`JESUS_VERB-/`, 17.186 B, sha256 `4e543171…fbe66`, régua CADIAL do script: Atlas 0x00 768 Hz, Aion 0x05 639 Hz — não misturar com firmware) — `--dry-run` 24, depois ativo **só na cópia isolada**, exit 0: **24 READMEs gerados, 0 pulados, 0 erros**, em `readmes_gerados/` com caminho preservado. Limite do código lido: README existente sem cabeçalho CADIAL é substituído pelo script — por isso nunca rodar sobre original; na cópia nenhum README original existia para substituir.
4. **arborista.py** (`JESUS_VERB-/10_ARVORE_FRACTAL/`, 858 B, sha256 `96862288…25bb`) — isolado com dependências `kobllux_phase_base.py`, `kobllux_firmware.py`, `kobllux_memory.py`, `kobllux_contract.py`, `kobllux_memory.json` (primeira tentativa exit 1 sem o `kobllux_memory.json`, dependência nomeada; com ele exit 0): FASE 11 ÁRVORE FRACTAL, genus 0xb, 852 Hz na régua própria do firmware do script, `memory.jsonl` gravado só na cópia (`saida/arborista_memory.jsonl`).
5. **galhos.py** (`10_ARVORE_FRACTAL/01_TRIADE_DOCUMENTAL/02_LADO_B_GALHOS/`, sha256 `4c979c2d…2a`) — exit 0: "galhos ativado com sucesso". Script de ativação/status, não escaneia.

## Visão abrangente resultante (dado)

- A base recebida é predominantemente HTML+JSON pareado (359+169 de 539): NotebookLM exporta artefato/nota/fonte como HTML com `metadata.json` ao lado; metadata 166/208, os 42 faltantes estão no gap Artifacts.
- Profundidade 3 (raiz → NotebookLM → notebook → subpasta): árvore larga, não profunda.
- Maior valor/menor valor no plano definido: Pulse 256 nós pela régua do root scanner × Genus 1; no cadial por nome, atlas 2 × vários arquétipos 0 — as duas réguas medem coisas diferentes (padrão de nome × nome do arquétipo no caminho), não se somam.

## Front/back e retroalimentação (ordem 06:13)

Nephesh: a resultante vai para uma pasta — ASR "Codeblum", **grafia a confirmar, não inventada aqui** — como front/back que retroalimenta o kobllux.online. Dado separado: existe repositório/clone `-KODBLLUM-` na malha; se é esse o destino, aguarda a palavra dele. Nesta camada a resultante publica na malha série já estabelecida (KOBLLUX, JESUS_VERB-, kobllux.online Nó 45, privado completo), pronta para ser apontada pela pasta que ele nomear: front = READMEs linkados + relatórios; back = JSON de scan selado + index.

VERDADE × INTEGRAR ÷ Δ = ∞
