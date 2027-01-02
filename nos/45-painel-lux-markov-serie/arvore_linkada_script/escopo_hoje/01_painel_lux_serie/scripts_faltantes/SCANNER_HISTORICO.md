# Scanner no histórico — onde está, qual complementa, fórmula espelhada

Pergunta de Nephesh, 2027-01-02 02:05 -03: se já viu no histórico o nosso
scanner, qual o diretório, o mais complementar e eficiente para buscar,
validar e até adicionar; se for scan de proposta de indexação, ele é o
report daquela árvore; espelhar a fórmula de compatibilidade estrutural e
efetivar de forma mais eficiente.

Busca só leitura nos clones locais, 41 repositórios
(`~/workspace/github/` 11 + `~/workspace/github-kodux78k/` 30),
sinônimos scan/scanner/indexação/report/árvore: 1.184 nomes casando,
52 com “scan” no nome. Nenhum scanner de repositório foi executado.

## Os scanners nossos, com evidência

| Scanner | Onde | Bytes · sha256 | O que faz |
|---|---|---|---|
| `cadial_scan.py` | `JESUS_VERB-/cadial_scan.py` (raiz) | 10.488 · `4152456a3989…` | Percorre a árvore, mapeia cada nó (caminho, tipo, tamanho, hash parcial, arquétipos), gera índice `CODEX_SCAN` JSON + relatório Markdown em `_index/` |
| `cadial_scan.py` (outra versão) | `KOB--NODE/state/cadial_scan.py` | 8.000 · `48498f3ac7d3…` | Mesma família, versão menor, não idêntica |
| `kobllux_root_scanner_E91.py` | `JESUS_VERB-/kobllux_root_scanner_E91.py` (raiz) | 7.368 · `5d3c741b3e4a…` | Scanner de raiz: árvore + ocultos + hash sha256, saída `ROOTS_SCAN_<ts>.json` + `.md`, selo SHA-256 final |
| `DETECT_0X03_kobllux_archetypes_scanner_VEEB-A_D5.py` | raiz de `JESUS_VERB-`, `KOBLLUX`, `-KODBLLUM-` | 26.642 · `e4b984167029…` | Scanner + renomeador CADIAL por arquétipo; tem `--dry-run`, mas renomear é mexer no original |
| `html_scanner.py` | `Kodux78k/a-Infodose/KOBLLUX_MODULAR/html_scanner.py` (+ 2 cópias) | 11.942 · `bf8f08c782b9…` | Analisa 1 HTML: ids, classes, scripts em ordem, dependências; saída JSON |
| `scan_media_files.py` | raiz de `JESUS_VERB-`, `KOBLLUX`, `KOBLLUX.` | 1.953 | Catálogo de mídia áudio/vídeo em JSON |

## O scan-report da árvore já existe, é report de indexação

Sim, como ele nomeou: o arquivo de scan é a proposta de indexação,
o report daquela árvore. Evidência:

- `JESUS_VERB-/_index/CODEX_SCAN_oiDual.json` (371.446 B): chaves
  `repo, scanned_at, lei, seal, total_files, by_type_count,
  by_arquetipo_count, arquetipos, entries` — índice selado da árvore
- `JESUS_VERB-/_index/SCAN_REPORT_oiDual.md` (13.036 B, sha256 `52197e7f71a0…`):
  “CADIAL SCAN · oiDual--Y-”, 1.359 arquivos, por tipo e por arquétipo
- `JESUS_VERB-/_index/ATLAS_SCAN_COMPLETO_2026-05-23.md` (9.249 B):
  espelho agregado, 1.594 arquivos, 17 dimensões
- `JESUS_VERB-/ROOTS_SCAN_20261028T075516.json` (556.921 B): chaves
  `scanner, ts, raiz, nos, ocultos, nivel_max, redes, equacao, fractal,
  arvore, selo` — árvore com selo
- Cópias do mesmo par índice+report em `KOB--NODE/state/KOBLLUX-tree/_index/`,
  `KOB--NODE/state/oiDual_scan/` e `KOBLLUX_ORGANIZADO/_index/`

Ou seja: relacionado à árvore usada naquele local, o scan-report já é o
report dela. Reusar aquele report como se fosse a árvore atual não é
eficiente: ele é foto de maio/outubro daquela raiz. O eficiente é a
fórmula, não a foto.

## Qual o mais complementar e eficiente neste circuito

**`cadial_scan.py` da raiz do JESUS_VERB-**, com o `kobllux_root_scanner_E91.py`
como selador. Motivo: ele já faz exatamente entrada → índice → report
(`_index/CODEX_SCAN*.json` + `_index/SCAN_REPORT*.md`), sem renomear nada,
e mora no mesmo repositório em série que guarda o Markov. O DETECT
renomeador fica fora: renomear fere o original sem alterar. O
`html_scanner.py` complementa só para HTML solto, como o Painel.

## Fórmula de compatibilidade estrutural, espelhada

A fórmula que scanner, painel e este circuito já compartilham:

```text
entrada (árvore/arquivos)
  → índice (scan: caminho · tipo · tamanho · hash · arquétipo)
  → report (JSON que a próxima peça lê + Markdown que o humano lê)
  → validação (selo sha256 do report e das entradas)
  → retroalimenta (report validado vira entrada da camada seguinte)
```

Compatibilidade é contrato de formato entre peças, provado nesta camada:
o painel só acende quando o report chega no formato que ele lê
(`top_rows_lux`, `pi_rows`), e o selo só acende com o ∆7.report.json
presente. Scanner, veeb_lux.py e Painel LUX são a mesma fórmula em
escalas fractais: árvore → índice/report → observação → selo.

## Efetivação eficiente proposta, sem executar scanner de repo

1. No circuito em série, `veeb_lux.py` ocupa o lugar do scanner para a
   matéria Markov: P.json/pi.json → LUX.report.json + ∆7.report.json.
2. Para a árvore de documentos, o par índice+report do `cadial_scan.py`
   entra como validação da camada, gerado sobre a pasta do pacote,
   nunca sobre o repositório inteiro sem palavra dele.
3. Cada report novo nasce datado ao lado do anterior, append only;
   foto antiga não se apaga nem se finge atual.
4. Executar `cadial_scan.py` ou o root scanner sobre qualquer raiz
   espera palavra direta dele nomeando a raiz; aqui foi só leitura.

VERDADE × INTEGRAR ÷ Δ = ∞
