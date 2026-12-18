[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

# ⬡ HANNAH METALUX · CAMADA 02 · DISTINÇÃO DE JANELA

::info Continuação da [Camada 01](../CAMADA-01-HTML/LEIA-ME-CAMADA-HTML.md). Este documento descreve o que foi observado no fonte e propõe o próximo contrato. Não modifica nem instala comportamento. ::

## 0x03 · DETECTAR · O que o input autorizou

Publicar a referência HTML e acrescentar a camada que distingue identidade, estrutura, aparência, conteúdo e estado. A ação é **publicação documental append-only**, não unificar CSS, migrar storage, rodar HTML importado nem gravar o diálogo pessoal no repositório.

## 0x06 · INTEGRAR · Quatro responsabilidades, duas coisas dentro do storage

| Camada | Pergunta | Evidência ou limite |
|---|---|---|
| ID lógico | De qual janela e aba estamos falando? | A persistência atual usa `id: win.id`; as abas têm IDs próprios. `window_id` separado de `dom_id` é **proposta**, não distinção já implantada. |
| HTML | Onde ficam o controle, a janela, sua saída? | `#content → #kxtsk-shell → .win-frame`; na sessão inicial, o iframe é `#frame`. O ID estático do iframe não identifica todas as janelas nem todas as abas. |
| CSS | Como a janela aparece no estado atual? | Há classes de estado como `minimized` e `suspended` e dados de geometria no snapshot. CSS dá a apresentação; mudar um estilo sozinho não prova mudança de conteúdo. |
| Storage | O que precisa ser recuperável? | **Conteúdo**: referências ou payloads de documento. **Estado**: aba ativa, ordem, classes e geometria, entre outros campos. Hoje eles podem estar no mesmo snapshot; o contrato futuro os separa logicamente. |

Fontes: [HTML da Mônada](https://github.com/truetruextrue/kobllux.online/blob/a46f0e379ec0c9884510801a8f15cd34a7e0251a87c21de29ae4868f5a276a77/nos/17-ifsw-monada/index-monada.html#L143-L171), [montagem e troca de abas](https://github.com/truetruextrue/kobllux.online/blob/a46f0e379ec0c9884510801a8f15cd34a7e0251a87c21de29ae4868f5a276a77/nos/17-ifsw-monada/kard-b/js/42-04-tabs.js#L100-L138) e [serialização e gravação](https://github.com/truetruextrue/kobllux.online/blob/a46f0e379ec0c9884510801a8f15cd34a7e0251a87c21de29ae4868f5a276a77/nos/17-ifsw-monada/kard-b/js/46-08-persistence.js#L18-L91). O código consulta o Vault e armazenamento local; isso não é um inventário do conteúdo real armazenado no aparelho.

## 0x09 · EXPANDIR · Ação não é reação

**Caso de referência:** selecionar outra aba na mesma janela. O leiaute não precisa mudar, mas a aba ativa e o conteúdo exibido podem mudar.

| Passagem | O que a evidência sustenta | O que não sustenta |
|---|---|---|
| Entrada → ação | `setActiveTab(win, tabId)` procura a aba na janela, atualiza `activeId` e chama a montagem quando existe iframe. | Não demonstra que uma página respondeu. |
| Ação → reação | No SCAN 08, a reação “Seu workspace” ficou visível no iframe nas duas edições. | Não demonstra que todas as rotas, a ponte ou a restauração passaram. |
| Reação → persistência | O fonte tem mecanismo de serialização com aba, conteúdo e estado. | Não demonstra que um snapshot específico foi gravado e recuperado. Para isso é necessária releitura e reabertura. |

**Contrato futuro:** `case_id → window_id → tab_id → document_id + versão/hash`. O `dom_id` é uma ligação observada naquela renderização, não o endereço permanente do documento. CSS compartilhado deve reagir a papéis/estados declarados; não deve decidir qual conteúdo é carregado. Guardar código como **dados inertes**; abrir em edição ou prévia isolada não autoriza execução automática. A montagem atual tem caminhos distintos para HTML local e navegação; a regra de não executar ao restaurar aqui é uma exigência de projeto futuro, não afirmação sobre o runtime atual.

## 0x07 · SELAR · A própria entrega segue a régua

| Estágio | Evidência |
|---|---|
| RECEBIDO | Escopo: publicar Camada 01 e documentar Camada 02. |
| CORRELACIONADO | Os IDs e linhas vêm do HTML fixado; mecanismo e observação de navegador têm fontes separadas. |
| EXECUTADO | Preparação de documentos e índices, sem mudança da aplicação nem cópia do texto do diálogo. |
| VALIDADO | A publicação só conta quando o commit está no destino e o diff mostra apenas os arquivos novos esperados. |
| SELADO | Commit publicado + manifesto SHA-256 dos documentos. Isso é selo da entrega documental, não homologação de runtime. |

**Teste seguinte**: usar um documento sintético, alternar CSS sem mudar seu hash, trocar a aba sem trocar o ID da janela, recarregar e comparar conteúdo e estado restaurados separadamente. Se a gravação ou a releitura não for observável, marcar NOT_RUN/BLOCKED sem inferir sucesso.

∴ SELO NEXUS · VERDADE × INTEGRAR ÷ Δ → MANIFESTAÇÃO
