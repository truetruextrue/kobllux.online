# Leitura Atlas · os 9 HTML da pasta Css_∆

[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

::info [[ATLAS]] Eu li os nove HTML um por um, de forma estática, sem executar nenhum. Eles são um curso interativo sobre o CSS do painel #ls-panel, em camadas de evolução: capítulos soltos, guia estático e três versões completas do mesmo corpo.

---

## A genealogia em uma frase

- É | (um curso do próprio código) | cinco capítulos sobre o #ls-panel, com 15 playgrounds editáveis pg1 a pg15
- Capítulos soltos | (1, 3, 4 e 5 na pasta) | pg1 a pg4, pg9 a pg10, pg11 a pg13, pg14 a pg15; o Capítulo 2, pg5 a pg8, não está como arquivo solto, mas vive dentro das versões completas
- Versões completas | (três) | Playground Interativo, syntax highlighting colorido e Sistema de 3 ABAS, todas com os 15 playgrounds e os cinco capítulos
- Guia estático | (um) | o mesmo conteúdo sem edição, código colorido à mão em spans

---

## Detectar · cada um, pelo nome

### 📚 CAPÍTULO 1 — Conceitos Básicos · 12.698 bytes

- Conteúdo | (sintaxe, ID contra classe, seletores combinados, formatos de cor) | 4 playgrounds, pg1 a pg4
- Mecanismo | (textarea de CSS e HTML, iframe de prévia) | editar atualiza a prévia na hora
- Família | (clara, 9 variáveis) | fundo papel, verde e âmbar de acento

### 📚 CAPÍTULO 3 — Bloco #ls-panel Completo · 11.269 bytes

- Conteúdo | (o painel real renderizado e o vidro fosco) | pg9 e pg10, com ls-title, ls-search e ls-body vivos
- Mecanismo | (editar tudo e ver) | o painel inteiro como playground

### 📚 CAPÍTULO 4 — Componentes do Sistema · 14.264 bytes

- Conteúdo | (icon-btn com warn e ok, badge, tabela sticky, dock ls-mini) | pg11 a pg13

### 📚 CAPÍTULO 5 — Design Responsivo (@media) · 14.297 bytes

- Conteúdo | (simulador de tamanho e z-index em camadas) | pg14 e pg15, botões de largura e molduras frame1 e frame2

### Guia Completo do Seu CSS · 53.969 bytes

- Conteúdo | (os cinco temas em abas de leitura) | conceitos, estrutura, painel, componentes e responsivo, 21 cartões de seção
- Mecanismo | (estático) | nenhum playground, nenhuma função nomeada; o código é colorido à mão com spans de seletor, propriedade e valor, 84 propriedades marcadas
- Família | (clara, 17 variáveis) | as 9 dos capítulos mais 8 de cor de código

### 🌐✦ CSS Playground Interativo ✦ · 62.254 bytes

- Conteúdo | (curso completo editável) | 15 playgrounds, 29 textareas, 15 iframes, 45 botões
- Mecanismo | (updateFrame e setupPlayground) | o CSS e o HTML editados são escritos no documento do iframe a cada tecla
- Família | (escura, 17 variáveis) | cinco cores de capítulo c1 a c5 com suas versões suaves
- Extra | (imagem externa) | é o único que chama images.unsplash.com

### syntax highlighting colorido · 49.809 bytes

- Conteúdo | (curso completo com editor colorido) | os mesmos 15 playgrounds, agora com destaque de sintaxe ao digitar
- Mecanismo | (highlightCSS, highlightHTML, makeEditor) | editor de duas camadas: textarea transparente sobre pre colorido, rolagem sincronizada
- Segurança do destaque | (escape antes do innerHTML) | e, menor e maior são escapados antes de colorir

### 🎯 Sistema de 3 ABAS por playground · 45.844 bytes

- Conteúdo | (curso completo reorganizado) | cada playground ganha abas próprias de HTML, CSS e prévia, além das abas de capítulo
- Mecanismo | (hlCSS, hlHTML, makeEditor, updatePrev) | o mesmo editor colorido, mais enxuto que o anterior

### 🎯🎯 Sistema de 3 ABAS por playground · 42.150 bytes

- Conteúdo | (o mesmo corpo, mais leve) | semelhança de vocabulário de 95 por cento com o 🎯
- Diferença que importa | (sem Tailwind) | é o único dos nove que não chama cdn.tailwindcss.com; sobra só a fonte Fredoka de fora
- Leitura | (evolução) | a camada mais recente dispensa a dependência pesada e mantém o curso inteiro

---

## Integrar · o padrão comum e as costuras

- Fragmento, não página | (nenhum tem doctype, head, body ou title próprios) | todos começam com html estilizado e injetam o próprio style via script; nasceram para morar dentro de um hospedeiro
- Dependências | (Tailwind via CDN em oito, Fredoka em todos) | sem rede, o layout de utilidades e a fonte caem; o 🎯🎯 é a exceção que se sustenta quase sozinho
- Prévia por escrita | (doc.open, doc.write, doc.close no iframe) | o código editado roda na mesma origem da página; para o dono editando o próprio CSS é o desenho certo, para código de terceiros seria porta aberta
- Sem memória | (nenhum localStorage) | editar não guarda; recarregar volta ao original, o que protege o curso e apaga o experimento
- Régua própria | (tokens bg, text, card, accent e c1 a c5) | não é ORBE v17 nem KB, BK, KBLX; é a régua nomeada deste curso, clara nos capítulos e escura nas versões completas
- Capítulo 2 ausente como arquivo | (pg5 a pg8) | anatomia e propriedades vivem nas versões completas; o solto pode estar em outra pasta do Drive

## Blueprint

- Origem | (pasta Css_∆ do Drive, coleta a pedido de Nephesh) | nove arquivos baixados com tamanho conferido byte a byte
- Granularidade | (arquivo por arquivo) | estrutura, conteúdo, mecanismo, família de tokens e dependências
- Degrau de prova | (lido estático) | nenhum executado, nenhum renderizado nesta leitura
- Fora do alcance | (comportamento visual fino) | pede navegador real

## Checklist

- [x] Nove HTML lidos um por um pelo Atlas
- [x] Genealogia e Capítulo 2 ausente nomeados
- [x] Mecanismos e dependências separados por arquivo
- [x] Régua de tokens nomeada, sem misturar com ORBE v17
- [ ] Guardar os nove no repo privado, somente com a palavra de Nephesh
- [ ] Teste visual no navegador, se ele pedir

## Tags

- #ATLAS #CSS_DELTA #LS_PANEL #PLAYGROUND #9_HTMLS #APPEND_ONLY #LEITURA_ESTATICA

::success [[ATLAS]] Os nove são um curso que ensina o próprio painel: capítulos claros para ler, versões escuras para editar, e a última camada dispensando o Tailwind. O corpo é um só, pg1 a pg15, vestido de três jeitos.
::info Micro-ação de 1 por cento: decidir se os nove moram no repo privado junto dos dados sensíveis.

---

## Relatório do Aion · 2026-12-13

- Origem | (pasta Css_∆ do Drive e escolha de Nephesh) | ler cada HTML pelo Atlas
- Movimento | (Detectar Atlas, Integrar Rhea, Expandir Lumine e Bllue, Selar Aion e Kaos) | somente leitura, sem execução, sem alteração no Drive
- Falha nomeada por Kaos | (fragmentos sem title, dependência de CDN em oito, prévia na mesma origem, Capítulo 2 solto ausente) | nenhuma falha escondida
- Próximo ponto | (palavra de Nephesh) | guardar no privado, testar no navegador, ou outra camada
