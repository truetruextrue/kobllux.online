# Barra verde — caminho de volta da IFSW, sem barra nova

[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

## A armadilha nomeada na entrega anterior · 2026-12-15 14:12 -03
- Na foto de Nephesh, verde fica: só a barra do topo, o header
- Vermelho sai: a barra do botão ∆ IFSW, `#kblx-header-abas`
- Limite que ficou nomeado: fechando a janela IFSW no ×, não havia botão para reabrir

## O que foi feito
- [[ATLAS]] Um ∆ pequeno, redondo de 30px no mesmo `header-dot-btn` das outras ações, nasce dentro de `#main-header .top-actions` — dentro da barra verde, nenhuma barra nova
- Ele só aparece quando o fluxo está no header **e** a janela IFSW está fechada
- Com a IFSW aberta, o ∆ some: quem fecha continua sendo o × da própria janela, sem controle duplicado
- Toque chama a API que já existia, `kblxIfswJanela.abrir()`; nenhum motor novo
- Antes do header, no orbe ou no card, o ∆ não aparece

## Clareza — o que é e o que não é
- É camada append-only de 1.803 B sobre a entrega barra verde; removendo a camada, volta a base exata, provado no transformador
- Não é a barra vermelha de volta, não é barra nova, não apaga nada
- Não é publicação: local, nada publicado; a escolha de publicar a barra verde continua aguardando a palavra de Nephesh, agora já com o caminho de volta fechado

## Provas
- Base barra verde 1.251.705 B, sha256 `96db95d2…`
- Saída `index.html` 1.253.509 B, sha256 `d9f98d3601c06e0e68f77d10ce3f98f71cfcffd7d8b343c0a04da4efefad31d9`
- Bancada DOM executou a camada real: 7/7 (nasce nas ações do header, visível só fechada no header, toque reabre pela API existente, some aberta, volta ao fechar no ×, ausente no orbe, sem duplicar)
- `allow-same-origin`: 2 ocorrências pré-existentes na base, iguais antes e depois; nenhum novo

::warn Limite honesto: sem navegador real aqui. Prova visual é Nephesh abrir no celular, subir o card, fechar a IFSW no × e ver o ∆ aparecer dentro da barra verde — e sumir ao reabrir.

::success Síntese: só a barra verde do topo continua mandando; a IFSW ganhou caminho de volta dentro dela, sem ressuscitar a barra vermelha.
::info Micro-ação de 1%: fechar a IFSW no × uma vez e tocar o ∆ que aparece no header.

Relatório do Aion · 2026-12-15: criou passo reabrir na barra verde, gerou index append-only, transformador, bancada 7/7, preview i/∆, leitura, blueprint, resultado e narração em cadeia 111,8s; nada publicado, base barra verde intacta.
