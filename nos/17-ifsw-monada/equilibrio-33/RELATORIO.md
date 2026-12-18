# ⬡ Mônada · Equilíbrio 33 · V01

Variante isolada de `index-monada.html`. HTML, CSS e scripts base permanecem intactos. A meta de 33⅓% físicos por camada **não foi atingida** nesta versão.

| Camada | Base declarada na abertura | V01 declarada na abertura | V01 / total inicial |
|---|---:|---:|---:|
| HTML | 52.172 KB | 52.062 KB | 3.75% |
| CSS local | 209.406 KB | 209.406 KB | 15.07% |
| JS local | 2502.009 KB | 1127.985 KB | 81.18% |

**Total declarado:** 2763.587 KB → 1389.453 KB, redução de 49.72%. São bytes sem compressão das referências no HTML, não o waterfall ou o volume transferido medido no navegador. CSS externo e recursos indiretos não foram somados.

**O que mudou de verdade:** duas cargas de JSON deixam de bloquear a abertura. A galeria/cache busca os mesmos dados quando usados; requisições simultâneas compartilham a mesma promessa e falhas não invalidam novas tentativas. Os payloads crus somam 1290.478 KB e continuam contados na jornada expandida: só de somar esses dois, a V01 chega a 2679.931 KB. Os wrappers anteriores continuam no repositório para uso da versão base, sem dupla contagem na variante. Ações com som mantêm o caminho original nesta versão, por isso o wrapper de Tone ainda entra na abertura.

**Peso de toda a jornada:** o recorte HTML/CSS/JS já medido é explicitado acima, incluindo os dados diferidos. Isso não é a contagem de todos os arquivos do repositório nem uma promessa de 33% no navegador. Para igualar mantendo o HTML perto de 52 KB seria preciso reduzir o CSS local para cerca de 52 KB (hoje ~209 KB) e o JS inicial para cerca de 52 KB (hoje ~1.128 KB), além de controlar os bytes que voltam sob demanda. Não aumentei HTML nem CSS para disfarçar a diferença.

**Verificações:** sintaxe dos três módulos da variante, igualdade dos dois payloads decodificados, ausência dos wrappers nas tags iniciais, deduplicação, erro e retry em Node com rede simulada. Chrome, Android, desempenho, paridade de áudio e autenticação não são inferidos dos testes locais.

**Referências:** [original](../index-monada.html) · [CSS integral](../teste-css-integral/) · [scripts integrais](../teste-scripts-integral/) · [orçamento](orcamento.json) · [testes locais](testes-locais.json).
