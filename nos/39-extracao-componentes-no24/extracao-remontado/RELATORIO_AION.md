# Relatório do Aion — extração de componentes Nó 24

Pedido de Nephesh 2026-12-31 19:17 -03. Original intacto: 640254 bytes, sha256 `5d5b80c7f6a27bcdb2be5d53a4f354719a6772ff25f5888517866a4de0cd6e6a` (reconferir no fechamento). Nada publicado, nada apagado.

## Números

- Componentes: **365** · por tipo {'html': 45, 'css': 11, 'js': 43, 'css-conteudo': 10, 'js-conteudo': 37, 'funcao': 207, 'dados': 12} · por camada {'região': 99, 'componente': 59, 'função': 207}
- Partição sequencial (regiões + trechos): 640254/640254 bytes = **100.0%**
- Funções nomeadas extraídas: 207 · dados ≥500 caracteres: 12
- Externos CDN: 9 · URLs referenciadas: 245 · IDs únicos: 188 · classes únicas: 115
- M1–M4 no índice: exits { m1: 0, m2: 0, m3: 0, m4: 0 }
- Chip do conjunto: sha256 `ecffda9700f38fc3fbaf4d1e8dad574163f1c8bb3d827bcf32a15bea0cf9300d`

## Lacunas e limites

- Extração estática, página não executada; funções/dados por brace matching simples — strings/template literals complexos podem cortar ou estender um trecho.
- Css/js puros, funções e dados duplicam bytes já presentes nas regiões: é a camada fractal, não cobertura nova.
- Regiões são filhos diretos de head/body; sub-regiões internas (chat, orb, painéis) aparecem como ids/classes no índice e dentro dos arquivos de região, não como arquivos separados além das funções/dados.
- Prova no celular pendente; identidade local×Pages não provada por download.

Eu seguro as duas pontas sem apagar nenhuma.

## Ciclo remontar → extrair de novo — 2026-12-31 20:05 -03

- Entrada: `no24_remontado_delta__1__0_eb0q.html`, baixado por Nephesh do remonta_delta no aparelho — 640.254 B, sha256 `5d5b80c7f6a27bcdb2be5d53a4f354719a6772ff25f5888517866a4de0cd6e6a`, idêntico ao original do Nó 24.
- Mesma extração fractal reaplicada (cópia adaptada do extrator, original do extrator intacto): **365 componentes** — html 45, css 11, js 43, css-conteudo 10, js-conteudo 37, funcao 207, dados 12; regiões 99, internos 59, funções 207.
- Cobertura da partição: **640.254/640.254 bytes = 100%**.
- Comparação componente a componente com a extração do Nó 39: **365/365 iguais** em arquivo, nome, tipo, bytes e sha256; 0 diferentes, 0 só de um lado. Arquivos físicos idênticos por hash nos 365.
- Chip do conjunto: sha256 `ecffda9700f38fc3fbaf4d1e8dad574163f1c8bb3d827bcf32a15bea0cf9300d`, mesmo da extração anterior; chip ascii/bin/bits idênticos; chip.json e INDICE_COMPONENTES.json diferem só em data de geração e caminho da entrada — nenhum dado de componente difere.
- M1–M4 exit 0 nos quatro.
- Ciclo provado: original → 99 deltas → remontado idêntico no aparelho → extração idêntica componente a componente.
- Não publicado nesta ordem. Append only.
