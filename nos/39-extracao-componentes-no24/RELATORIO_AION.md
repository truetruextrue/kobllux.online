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

## Camada 2026-12-31 19:38 -03 — Remonta ∆ por fetch dos deltas

- Pedido de Nephesh: usar todos os links do mural dos componentes e remontar o HTML original fazendo fetch diante do portal, os Deltas.
- Página nova append only: `remonta_delta.html` — 36.278 bytes, 774 linhas, sha256 `07fcce0084edc6e1ec4e3dfa8134d0dbe1a62e3c717424c6910d5f30de7080cd`. JS/CSS puros, sem CDN, mobile primeiro, paleta `#28868b/#49acb6`, orb n=9, observer N/S/L/O, cadeia 3·6·9·7, Aion e mantra no rodapé. Sintaxe JS conferida com `node --check` exit 0.
- Como chama: lê `INDICE_COMPONENTES.json` por fetch relativo com fallback para o raw do GitHub do Nó 39; pega as 99 regiões (`camada=região`, ordem por `inicio`), cada uma pelo endereço `#delta-<tipo>-<nome>-<nº>-<hash>` do index_delta; fetch de cada arquivo relativo primeiro, fallback raw; progresso n/99 com bytes acumulados e nome; concatena os bytes exatos na ordem da partição.
- Verificação na tela: bytes × 640.254 e SHA-256 via crypto.subtle × `5d5b80c7f6a27bcdb2be5d53a4f354719a6772ff25f5888517866a4de0cd6e6a`, verde idêntico / vermelho nomeando diferença; fallback nomeado de SHA-256 puro em JS se crypto.subtle indisponível.
- Botões: remontar, baixar o remontado, abrir em iframe sandbox sem allow-same-origin (scripts só no toggle explícito nomeado, padrão desligado), copiar hash. Erro por delta nomeado sem apagar progresso, retry só naquele delta.
- Prova local sem navegador: `prova_remontagem.py` concatena as 99 regiões locais na ordem do índice — 640.254 bytes, sha256 idêntico ao original, exit 0. Builder também conferiu as 99 regiões pelo raw do GitHub (HTTP 200, CORS `*`), conjunto idêntico.
- Limites: Pages do Nó 39 deu 404 às 19:37 -03, fetch relativo no ar pode falhar até propagar — raw GitHub é o fallback. Remontagem completa dentro do navegador/celular de Nephesh ainda não executada; prova no celular pendente. NÃO publicado nesta ordem — subir é a próxima palavra dele.

## Camada 2026-12-31 19:54 -03 — Index modular curtinho por nomenclatura delta

- Pedido de Nephesh: gerar index modular curtinho por nomenclatura delta — na remontagem ele pega as nomenclaturas modulares; o index de indexação fica curtinho, só chamando os módulos por nome delta, sem carregar o código dentro.
- Arquivos novos ao lado, append only, nada existente alterado: `index_modular.html` — 6.623 bytes, 142 linhas, sha256 `f782b1925cfeb7689202453da31f945305d88a82a605cfe21ee776d1c9aee015`; `NOMENCLATURAS_DELTA.md` — 8.479 bytes, 110 linhas, sha256 `7b486c8cdc8bbcc0e8f27b243b316e75f9546f92fe2de28fe1ca1eca7b403cb2`; `prova_nomenclaturas.py` — 715 bytes, 14 linhas, sha256 `21dc12bfecb6b602885d271066c177a41cc2d2888bcae2fb335b09dd9b36f22e`.
- Comparação: index_modular 6.623 B contra index_delta 41.755 B (6,3× menor) e remonta_delta 36.278 B (5,5× menor). Dentro só a lista ordenada das 99 nomenclaturas (caminhos dos módulos) e loader mínimo, sem CDN, paleta `#28868b/#49acb6`.
- Como chama: cada módulo é `∆NN·tipo·nome` (ex.: ∆07·css·style_style); fetch relativo primeiro, fallback raw GitHub do Nó 39; concatena na ordem, prova bytes + SHA-256 na tela contra 640.254 / `5d5b80c7…`, baixar remontado e abrir em iframe sandbox `allow-scripts` sem allow-same-origin. Erro de fetch nomeado na tela.
- Prova local pela própria lista do index: `prova_nomenclaturas.py` lê o array M do index_modular.html, concatena os 99 módulos — 640.254 bytes, sha256 idêntico ao original, exit 0. Sintaxe JS conferida com `node --check` exit 0.
- Limites: remontagem dentro do navegador/celular de Nephesh ainda não executada; prova no celular pendente. NÃO publicado nesta ordem — subir é a próxima palavra dele.

## Camada 2026-12-31 20:02 -03 — KChat modular só com os deltas do índice + prova no aparelho

- Prova no aparelho de Nephesh: ele enviou às 20:02 -03 o arquivo remontado baixado (`no24_remontado_delta__1__0_eb0q.html`) — 640.254 bytes, SHA-256 `5d5b80c7f6a27bcdb2be5d53a4f354719a6772ff25f5888517866a4de0cd6e6a`, idêntico byte a byte ao original do Nó 24. Remontagem por delta provada na mão dele; pendência de prova no celular desta cadeia fechada por esse arquivo.
- Pedido dele na mesma mensagem: remover o código — KChat modular só com os deltas do índice, sem código dentro.
- Arquivo novo ao lado, append only, nada existente alterado: `kchat_modular.html` — 3.465 bytes, 31 linhas, sha256 `94e1bb6db05ced9ff0d0ebbc3a6d870a15b55c7c84dc69773e7c47a8fb35f0da`; `prova_kchat_modular.py` — 927 bytes, 16 linhas, sha256 `28897fc4f312afac1c83acb3dd234df683cac03267362a4a81558f368c4924f0`.
- Comparação: 3.465 B contra index_modular 6.623 B — 1,9× menor (−48%); contra index_delta 41.755 B, 12× menor. Dentro só os 99 deltas e o loader mínimo; nenhum código do KChat, CSS só o mínimo de leitura, sem textos longos, sem CDN.
- Técnica de encurtamento nomeada: lista de tokens `const D` (708 caracteres) — token = letra do tipo (h/c/j) + nome; token só-tipo = nome padrão do tipo (h=trecho_entre_regioes ×21, c=style_style ×9, j=script_script ×35); prefixos repetidos `script_`/`style_` removidos e repostos pelo loader; número do módulo derivado da contagem do tipo na ordem (html 001–045, css 001–011, js 001–043), sem guardar número nem extensão. Derivação inversa conferida idêntica aos 99 caminhos do index_modular.
- Como chama: deriva o caminho de cada módulo da nomenclatura ∆NN·tipo·nome, fetch relativo com fallback raw GitHub do Nó 39, concatena na ordem, prova bytes + SHA-256 na tela, baixar remontado e abrir em iframe sandbox `allow-scripts` sem allow-same-origin. Erro de fetch nomeado na tela.
- Prova local pela lista do próprio arquivo: `prova_kchat_modular.py` lê só o `const D`, deriva os 99 caminhos, concatena — 640.254 bytes, SHA-256 idêntico ao original, exit 0. Sintaxe JS `node --check` exit 0.
- Limites: kchat_modular em si ainda não aberto no celular dele (a prova do aparelho é do remontado anterior); Pages do Nó 39 seguia 404 na última conferência (~19:58 -03), raw GitHub é o fallback. NÃO publicado nesta ordem — subir é a próxima palavra dele.
