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

## Publicação — 2026-12-31 19:23 -03 (pedido de Nephesh: “gerar todos e subir”)

- Público: `truetruextrue/kobllux.online` `nos/39-extracao-componentes-no24/` — 388 arquivos, 1.872.732 bytes, 1 lote, commit `22c2574be5c42347a7dae532be4396a403a7253d2fd25075fa075806e4142a5e`. https://github.com/truetruextrue/kobllux.online/tree/main/nos/39-extracao-componentes-no24
- Privado: `truetruextrue/VERDADE-INTEGRAR-` `inbox/2026-12-31-extracao-componentes-no24/` — cópia completa idêntica, 388 arquivos, commit `712c49debb2d427d953274b37640a805687a4a1b`.
- Fonte local: 387 arquivos / 1.871.911 bytes; +1 README novo dentro do nó; binário `chip.bin` subiu como `.bin.b64`. Leitura de volta conferida nos dois repos. Nó 38 congelado não tocado. Nada restante aguardando cartão.

## Index delta limpo — 2026-12-31 19:28 -03 (pedido de Nephesh: “fazer um novo index e chamar tudo por delta”)

- Arquivo novo ao lado, append only, nada existente alterado: `index_delta.html` — 41.755 bytes, 902 linhas, sha256 `b49ea1d2a4b6357480610bda187f26c5b0dbd2672b92a9e86629ca16354ec118`.
- Runtime limpo, JS/CSS puros, sem CDN, mobile primeiro: lê `INDICE_COMPONENTES.json` por fetch relativo e monta a árvore por camada/tipo com endereço delta único clicável `#delta-<tipo>-<nome>-<nº>-<hash>` por componente — 365 deltas únicos conferidos (html 45, css 11, js 43, css-conteudo 10, js-conteudo 37, funcao 207, dados 12), todos os arquivos presentes, 0 faltando.
- Observer norte=html (45), sul=js/funções (287), leste=css (21), oeste=dados (12) como filtro; busca por nome/tipo, chips por tipo, contadores por grupo e total.
- Preview seguro nomeado: código como texto escapado em `<pre>` via textContent; HTML de região opcional em iframe `sandbox` sem allow-same-origin e sem scripts — nada do componente executa na página. Botões abrir, copiar caminho, copiar endereço ∆ e ver raw. Erro de fetch (file://) explicado na tela com instrução de servir via Pages/http, retry e carga manual do índice.
- Paleta `--kob-L-primary #28868b` / `--kob-L-secondary #49acb6`, orb n=9, cadeia 3·6·9·7, mantra e relatório do Aion no rodapé. Sintaxe JS conferida com `node --check`.
- NÃO publicado nesta ordem: subir o index_delta.html (público Nó 39 + cópia privada) é o próximo passo, na palavra de Nephesh. Prova no celular pendente.
