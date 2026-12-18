[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

# HANNAH METALUX · CAMADA DE SCRIPTS INTEGRAL · NÓ 17

Camadas referenciais: [HTML](../relatorios/CAMADA-01-HTML/HANNAH-METALUX-MONADA-CAMADA01-REGUA-3697.md) e [CSS integral](../teste-css-integral/index.html). Camada atual: scripts, polos **agir e retornar**. O HTML, CSS e scripts originais ficaram intactos.

## 0x03 · Detectar
Fonte: snapshot c9c837f1e7ded159a9c1ecf03dbf06cf792bf7dbf2196a33833a6bc6c2785345. SHA-256 do HTML: `66e038eb693e200253601e2c46c8f69aa0be65199c5896730f182a4571991fd4`. As **63 referências script[src] locais** foram lidas e analisadas sintaticamente com Acorn 8.19.2; todas passaram nessa etapa, somando **2.502.009 B**. Vendor: 1 arquivos / 222,811 B; Configuração: 1 arquivos / 166 B; Motor: 58 arquivos / 548,941 B; Payload: 3 arquivos / 1,730,091 B. Há três tags sem src e vazias no HTML-fonte, nas linhas 361, 363 e 407; dois slots JSON e um text/plain. Não contam como três executáveis adicionais. Inclui todo o JS local diretamente declarado no index, não todos os recursos que serviços ou outras páginas podem carregar.

## 0x06 · Integrar · três camadas e seis polos
HTML: identificar/ligar; CSS: unificar/distinguir; scripts: agir/retornar. A [matriz](inventario-scripts.csv) liga cada arquivo à ordem no HTML, byte-size, hash, funções, chamadas e linhas de amostra para sinais de DOM, eventos, rede, armazenamento, áudio ou conta. Etiquetas sobrepõem-se. Contagens de funções e chamadas são nós sintáticos, não telemetria de execução. Vendor e payload ficam distintos dos motores e da configuração.

## 0x09 · Expandir · nove potenciais
| Potencial | Evidência ou limite |
|---|---|
| P01 HTML→HTML | Tags mapeadas na ordem e na linha do fonte. |
| P02 HTML→CSS | Inventário CSS referenciado, sem inferir cascata. |
| P03 HTML→script | Clique na aba observado no Chrome. |
| P04 CSS→HTML | Escopo visual pertence ao teste CSS, não foi reensaiado. |
| P05 CSS→CSS | Fronteira referenciada, não homologada aqui. |
| P06 CSS→script | Classe de suspensão observada no DOM. |
| P07 script→HTML | Seleção exibiu Introdução.md no iframe. |
| P08 script→CSS | Sinais estáticos de DOM; tema demonstrado na etapa anterior. |
| P09 script→script | Após recarga, o mesmo documento seguiu visível. O backend específico não foi medido. |

**Saída executada com a Mônada original:** a sessão iniciou suspensa. No checkpoint após o primeiro clique em Retomar ainda estava suspensa; não atribuí sucesso a esse clique. A seleção de Introdução.md trouxe de volta o iframe e mostrou “Bem-vindo ao iFSw”; o mesmo título estava visível após recarregar. Nada disso prova que todos os 63 scripts executaram ou que todas as funções foram exercitadas. [Recibo sanitizado](saida-observada.json).

## 0x07 · Selar
Sete verificações: origem fixada; identidade por caminho e hash; ordem do HTML e sintaxe; vínculo com a camada CSS; ação na aba; reação na interface e após recarga; continuidade no JSON, CSV e manifesto. Sem login, áudio ou Android físico nesta rodada.

### Base para o próximo ajuste, sem aplicar mudanças
Total medido: 2,763,587 B. O HTML inclui inline; os demais valores são arquivos locais externos, sem dupla contagem.

| Camada | Bytes | Peso físico | Meta conceitual |
|---|---:|---:|---:|
| HTML | 52,172 | 1.89% | 33⅓% |
| CSS local | 209,406 | 7.58% | 33⅓% |
| Scripts locais | 2,502,009 | 90.53% | 33⅓% |

A próxima etapa é definir o peso operacional que será equilibrado e validar as mudanças em cópia de teste. Não inflar HTML/CSS nem retirar funções só para igualar bytes.
