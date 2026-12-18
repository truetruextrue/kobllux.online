[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

# ⬡ HANNAH METALUX · PILOTO CSS · 3% · NÓ 17

::info Camada referencial: [Camada 01 integral · HTML da Mônada](../CAMADA-01-HTML/HANNAH-METALUX-MONADA-CAMADA01-REGUA-3697.md). Camada em análise: CSS. Parte: faixa Contexto · Tema Dia, com reflexo na faixa Janela. Recorte físico: 6.056 B de 209.406 B (2,89%); não muda o peso conceitual de 33⅓%. ::

## 0x03 · Detectar · Régua e recorte
HTML, CSS e script mantêm 100/300 unidades simbólicas cada (33⅓%). Neste piloto, interpretei 3% como **recorte físico por bytes do conjunto de 40 CSS locais**, não como troca do peso conceitual. Total 209.406 B; 3% = 6.282,18 B. Selecionei uma folha inteira, `06-d46-day-override.css`: 6.056 B, **2,892%**. Não cortei regras para forçar a igualdade. A folha é referência, não patch.

## 0x06 · Integrar · Seis polos
| Eixo | Polo 1 | Polo 2 |
|---|---|---|
| HTML | Identificar `#frame` | Ligar ao Workspace declarado |
| CSS | Compartilhar a família de janelas por classe | Distinguir a aparência diurna e o estado suspenso |
| Script | Receber clique em tema | Mostrar a reação e restaurar a escolha na recarga |

Na folha, linhas 3–22: tokens do tema claro, com `html[data-theme]`; linhas 25–46: moldura e controles da janela sob `#stackWrap`; linhas 51–58: aparência do indicador e estado suspenso. O `data-mode` observado no body é evidência do modo exibido, não uma prova isolada de qual regra venceu.

## 0x09 · Expandir · Nove potenciais
| Potencial | Evidência e estado |
|---|---|
| P01 HTML→HTML | Janela e iframe mantiveram os mesmos IDs. |
| P02 HTML→CSS | Ganchos da folha e da estrutura mapeados. |
| P03 HTML→Script | Clique real no controle de tema. |
| P04 CSS→HTML | Escopo sob `#stackWrap` lido no fonte; alcance total não medido no navegador. |
| P05 CSS→CSS | Compatibilidade dos 40 arquivos com o inventário anterior conferida por hash; cascata integral não testada. |
| P06 CSS→Script | Modo visível mudou de Noite para Dia; regra vencedora por propriedade não medida. |
| P07 Script→HTML | O mesmo destino do iframe permaneceu após o clique. |
| P08 Script→CSS | Tema persistiu após recarga; hash do documento exibido não medido nesta sessão. |
| P09 Script→Script | Tema restaurado; não comprova restauração geral do Vault ou de todos os estados. |

**Saída observada com a aplicação original no Chrome:** Noite → clique → Dia → recarga → Dia. O iframe `#frame` da janela `#session-iframe` continuou apontando para o Workspace; “Seu workspace” apareceu após a recarga.

## 0x07 · Selar · Sete comprovantes
1. Origem: snapshot do commit c9c837f1e7ded159a9c1ecf03dbf06cf792bf7dbf2196a33833a6bc6c2785345.
2. Identidade: IDs observados antes e depois.
3. Estrutura: destino do iframe registrado sem parâmetros.
4. Aparência: estado Dia lido na interface após ação e recarga.
5. Ação: clique no controle original.
6. Reação: tema restaurado e Workspace visível; não generalizar ao restante da aplicação.
7. Continuidade: recibo JSON e hashes por arquivo no pacote.

**Código completo e saída são coisas diferentes.** No ZIP entregue no chat, `monada/` contém a cópia integral dos arquivos do Nó 17 fora de relatórios, incluindo os **63 scripts e os 40 CSS locais diretamente referenciados**, além de aplicações e assets da própria pasta. Nenhum HTML, CSS ou script original foi reescrito. A folha remota continua remota; serviços externos e dependências fora da pasta não foram empacotados. A cópia local não foi homologada como offline. Não execute código importado de origem não verificada.

Para rever a saída, veja [saida-observada.json](saida-observada.json) ou abra a [Mônada executada no GitHub Pages](https://truetruextrue.github.io/kobllux.online/nos/17-ifsw-monada/index-monada.html). Nenhuma alteração no repositório; dados e chaves da sessão não foram coletados.
