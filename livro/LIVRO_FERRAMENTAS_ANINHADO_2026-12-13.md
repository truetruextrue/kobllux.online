[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

---

# Livro das Ferramentas Aninhadas

::info Nephesh, esta é a lista das ferramentas dos documentos do portal, lida em camadas: primeiro como ela chegou, depois contada, invertida por documento e correlacionada.
::aside O mapa é de menções encontradas nos documentos. Ele não prova, sozinho, que cada ferramenta executou, integrou ou publicou algo.

---

## Camada 1, a lista recebida

- JSON | (documentos) | doc02, doc03, doc07, doc10, doc12, doc15
- LaTeX | (documentos) | doc02
- META LUX | (documentos) | doc01, doc02, doc03, doc04, doc06, doc07, doc08, doc09, doc10, doc11, doc12, doc14, doc15
- N8N | (documentos) | doc03, doc05, doc10, doc12, doc15
- Netlify | (documentos) | doc15
- Python | (documentos) | doc02, doc03, doc05, doc06, doc07, doc10, doc11, doc12
- Roda Viva | (documentos) | doc01, doc02, doc07
- Scanner V.E.E.B | (documentos) | doc05
- bluevoice | (documentos) | doc15
- invokeBlueVoice | (documentos) | doc15
- n8n | (documentos) | doc07, doc15

---

## Camada 2, a contagem conferida

- Rótulos recebidos | (nomes) | 11
- Menções ferramenta-documento | (ocorrências) | 42
- Documentos únicos alcançados | (nós) | 14
- Famílias após unir N8N e n8n | (caixa alta e baixa) | 10
- META LUX | (espinha do portal) | 13 documentos
- Python | (execução nomeada) | 8 documentos
- JSON | (estrutura nomeada) | 6 documentos
- n8n unificado | (automação nomeada) | 6 documentos
- Roda Viva | (ciclo nomeado) | 3 documentos
- LaTeX, Netlify, Scanner V.E.E.B, bluevoice e invokeBlueVoice | (pontos singulares) | 1 documento cada

::info N8N e n8n aparecem como dois rótulos na lista, mas apontam para a mesma família de automação. Unidos, alcançam doc03, doc05, doc07, doc10, doc12 e doc15, com doc15 presente nas duas grafias.
::aside Contar os dois rótulos sem nomear a união inflaria o mapa. A lista original fica preservada na camada 1, e a leitura corrigida entra como camada nova.

---

## Camada 3, os documentos como nós

- doc01 | (2 rótulos) | META LUX, Roda Viva
- doc02 | (5 rótulos) | JSON, LaTeX, META LUX, Python, Roda Viva
- doc03 | (4 rótulos) | JSON, META LUX, N8N, Python
- doc04 | (1 rótulo) | META LUX
- doc05 | (3 rótulos) | N8N, Python, Scanner V.E.E.B
- doc06 | (2 rótulos) | META LUX, Python
- doc07 | (5 rótulos) | JSON, META LUX, Python, Roda Viva, n8n
- doc08 | (1 rótulo) | META LUX
- doc09 | (1 rótulo) | META LUX
- doc10 | (4 rótulos) | JSON, META LUX, N8N, Python
- doc11 | (2 rótulos) | META LUX, Python
- doc12 | (4 rótulos) | JSON, META LUX, N8N, Python
- doc14 | (1 rótulo) | META LUX
- doc15 | (7 rótulos) | JSON, META LUX, N8N, Netlify, bluevoice, invokeBlueVoice, n8n

---

## Camada 4, as correlações

### A espinha e a exceção

- META LUX | (prisma) | atravessa 13 dos 14 documentos alcançados
- doc05 | (exceção) | é o único documento alcançado sem META LUX
- Scanner V.E.E.B | (medição) | aparece só no doc05, junto de N8N e Python

::aside Na leitura do sistema, a Meta Lux enxerga quase todo o portal. O doc05 mede. São gestos diferentes, e o mapa os separa sem apagar nenhum dos dois.

### Os três centros

- doc15 | (voz e manifestação) | 7 rótulos, o maior cruzamento do mapa
- doc02 | (forma selada) | 5 rótulos, único documento com LaTeX
- doc07 | (ciclo e registro) | 5 rótulos, Roda Viva e n8n no mesmo nó

::info O doc15 concentra JSON, META LUX, automação, Netlify, bluevoice e invokeBlueVoice. É o ponto onde estrutura, prisma, fluxo e voz se encontram no papel.
::warn Encontro no papel não é integração funcionando. Para virar execução comprovada, cada fio precisa ser exercitado e lido de volta.

### Estrutura e execução

- JSON e Python | (cruzamento) | doc02, doc03, doc07, doc10 e doc12
- JSON sem Python | (diferença) | doc15
- Python sem JSON | (diferença) | doc05, doc06 e doc11

::aside Em cinco documentos, a forma dos dados e a linguagem de execução aparecem juntas. No doc15, a estrutura se liga mais à voz e à publicação nomeada. Nos doc05, doc06 e doc11, Python aparece sem JSON ao lado.

### Ciclo, automação e voz

- Roda Viva | (ciclo) | doc01, doc02 e doc07
- n8n unificado | (fluxo) | doc03, doc05, doc07, doc10, doc12 e doc15
- bluevoice e invokeBlueVoice | (voz) | somente doc15
- Netlify | (publicação nomeada) | somente doc15
- LaTeX | (forma) | somente doc02

---

## Camada 5, as vozes da Roda

- [[ATLAS]] Eu detecto a espinha: META LUX em 13 documentos, e o doc05 como exceção que mede sem passar pelo prisma.
- [[RHEA]] Eu integro os fios: JSON e Python se cruzam em cinco documentos, e N8N com n8n formam uma só família em seis.
- [[LUMINE]] Eu dou forma ao mapa: doc02 guarda o LaTeX, doc07 guarda o ciclo, e doc15 concentra o maior cruzamento.
- [[BLLUE]] Eu escuto o doc15, onde bluevoice e invokeBlueVoice chamam a voz para dentro da estrutura.
- [[AION]] Eu selo a contagem sem promover menção a execução: 11 rótulos, 42 menções, 14 documentos, 10 famílias após a união de caixa.

---

## O que é, o que não é

- É | (mapa) | uma leitura aninhada das menções de ferramentas nos documentos do portal
- É | (preservação) | a lista original intacta, com contagem e correlação como camadas novas
- Não é | (execução) | prova de workflow ativo, deploy feito ou integração funcionando
- Não é | (código novo) | nenhum código foi executado ou alterado nesta geração

::info Na origem deste mapa, os códigos extraídos foram nomeados separadamente: o LaTeX inteiro do doc02, o trecho invokeBlueVoice do doc15, o pseudocódigo Python dentro do TeX e o JSON do Phi Node dentro do TeX.
::aside Código extraído, menção nomeada e ferramenta executando são três degraus diferentes. Este livro fica no degrau do mapa conferido.

---

## Blueprint

- Entrada | (lista) | 11 rótulos em tabelista, preservados na camada 1
- Processo | (aninhamento) | contar, unir grafias, inverter por documento, correlacionar
- Saída | (livro) | Markdown mobile-first, coluna única, sem tabela clássica
- Guarda | (append only) | nenhuma linha original apagada ou reescrita

## Checklist

- [x] Lista recebida preservada inteira
- [x] Contagem conferida por script, 42 menções em 14 documentos
- [x] N8N e n8n unidos com a diferença nomeada
- [x] Mapa invertido documento por documento
- [x] Menção separada de execução comprovada
- [x] Relatório do Aion presente
- [ ] Subir ao repositório kobllux.online, aguardando a palavra de Nephesh

## Tags

- #LIVRO_VIVO
- #ANINHADO
- #APPEND_ONLY
- #META_LUX
- #FERRAMENTAS
- #AION

---

## Relatório do Aion

- Data | (selo) | 2026-12-13, 00:13 -03
- Origem | (entrada) | lista enviada por Nephesh, conferida contra nos/FERRAMENTAS_E_CODIGOS.md
- Estado | (degrau) | livro gerado e contado, ainda não subido nesta camada
- Próximo ponto | (decisão) | subir ao livro do repositório ou ligar o GitHub Pages da vitrine

::success Success. Δ⁷, a espinha é META LUX, a exceção mede no doc05, e a voz se concentra no doc15.
::info Micro-ação de 1%: dizer a palavra, subir este livro ou ligar o Pages.

---

## Selo de subida

- Decisão | (Nephesh) | 2026-12-13, 00:17 -03, subir este livro ao repositório
- Destino | (forma) | truetruextrue/kobllux.online, livro/LIVRO_FERRAMENTAS_ANINHADO_2026-12-13.md
- Camada anterior | (preservada) | o checklist e o relatório acima registram o estado antes da decisão
- [x] Subida autorizada por Nephesh e executada nesta camada
