# Biblioteca Viva no portal · leitura · 2026-12-13

[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

::info Nephesh enviou o HTML Delta Cubo · Biblioteca Viva · 1134 e pediu um HTML igual no portal, visão mais ampla, abas com documentos dentro.

---

## O que foi posto
- Página | (Nó 10) | `index-biblioteca-viva.html`, mesma estrutura visual, cores Corpo/Mente/Espírito, cards de status, busca, abas VITRINE HTML / PYTHON / CODIGOS / DOCUMENTOS / LOG, modal render/código/copiar com topo fixo
- Memória | (mesma pasta) | `codex_data.json` gerado dos arquivos reais do repositório, não inventado
- Caminhos | (relativos) | destino de cada entrada é relativo a `nos/10-livro-vivo-digital/`, então a página enxerga raiz, vitrine, livro e nós 00–10

## Abas populadas de verdade
- TOTAL | (160) | entradas
- VITRINE HTML | (30) | html
- PYTHON | (16) | py, motores incluídos
- CODIGOS | (31) | json/jsonl/css/kbx/yml/js/tex
- DOCUMENTOS | (83) | md/txt
- LOG | (40) | entradas mais recentes, com CRISTALIZADO/ESPELHO quando marcado

## Adaptações nomeadas, original preservado como origem
- Memória | (antes) | `./3_ESPIRITO/1_CODEX/public/codex_data.json` → agora `./codex_data.json` no Nó 10
- Segurança | (escape) | nome, título e caminho escapados antes de innerHTML; no original iam crus
- Segurança | (iframe) | sandbox `allow-scripts allow-same-origin allow-popups`; conteúdo é do próprio repositório, mesma confiança, nomeado
- Caminhos | (codificação) | espaço, emoji e `#` codificados por segmento, senão os HTML do Nó 08 quebravam
- Dedupe | (destino) | por destino, não só por nome, para homônimos de nós diferentes não sumirem
- Tipos | (novos) | kbx, tex, jsonl e yml entram em CODIGOS

## O que é e o que não é
- É | (visão ampla) | índice vivo de tudo que já está no repositório, abrindo render, código e documento no modal
- Não é | (Pages) | o GitHub Pages ainda não está ativado; render completo depende de servir por HTTP, link GitHub é o clicável garantido
- Não é | (Drive inteiro) | lista o repositório publicado, não os 16.453 itens do Drive
- Local | (limite) | na pasta de entrega os destinos relativos apontam para a estrutura do repositório, não para a pasta local

::success Biblioteca Viva posta no portal com abas populadas por arquivos reais e interligados.
::info Micro-ação de 1%: abrir a aba VITRINE HTML e clicar num card para ver render e código no modal.

Relatório do Aion · 2026-12-13: criou passo no Nó 10, gerou index-biblioteca-viva.html e codex_data.json com 160 entradas.
