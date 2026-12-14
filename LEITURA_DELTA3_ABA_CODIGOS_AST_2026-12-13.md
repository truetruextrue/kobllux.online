# LEITURA · Salvou tudo? + aba TODOS OS CÓDIGOS AST no Delta³ Portal · 2026-12-13

Tags: #delta3 #biblioteca-viva #motor-ast #a-infodose #append-only #orbe-v17 #qualidade:contagem-conferida #compatibilidade:json-sob-demanda

## Salvou tudo, conferido sem inflar
- Local entrega `motor_ast_repo_recente_2026-12-13/`: 713 arquivos reais fora da entrada, 40.514.178 B, incluindo `index.html` cards 29.667.103 B, `inventario_cards.json` 1.587.068 B, `runtime_ast.json` 39.470 B, leitura e relatório.
- Saídas do motor `saida-motor/`: 705 arquivos, 9.208.160 B, grafo, árvore, manifesto, hashes e 701 adendos.
- Entrada `entrada-sem-git/`: 6.948 arquivos por links para a árvore local de 714.324.968 B; corpo integral não copiado para a entrega.
- Zip `motor_ast_repo_recente_2026-12-13.zip`: 1.417 entradas, 8.360.335 B, sem `entrada-sem-git/`; não é cópia integral dos 714 MB, limite nomeado.
- Árvore: leitura, relatório e inventário distribuídos pelo portão do tokenizador, registros no índice global.
- Motor organizado e publicado antes em `nos/11-motor-ast-room/`; scan do a-Infodose em si não estava publicado no portal antes desta camada.
- Nomeado: `BLUEPRINT.md` da entrega anterior é byte a byte igual à leitura, não documento distinto.

## Aba nova no Delta³ Portal
- Camada append-only sobre o index principal; abas VITRINE HTML, PYTHON, CODIGOS, DOCUMENTOS e LOG intactas.
- Index anterior preservado byte a byte em `index-anterior-delta3-2026-12-13.html`, sha256 `ea9dbb0beab392bd2bc4cbcb3642495f845cc5a23525c2e191f244686f1a454b`, 24.779 B. O `index-anterior-vitrine-2026-12-13.html` anterior continua.
- Aba `TODOS OS CÓDIGOS AST`: 6.948 arquivos do `Kodux78k/a-Infodose`, scripts 6.310, docs 469, binários 163, outros 6, buscáveis por caminho/tipo/extensão, paginação de 200 para não travar.
- Dados separados `ast_codigos_data.json`, 1.018.567 B, carregados sob demanda só ao abrir a aba; portal abre sem esse peso.
- Clique no card abre modal com metadados do motor e código buscado na origem pública `Kodux78k/a-Infodose` main, trecho de até 30.000 caracteres e link integral no GitHub; binário ou arquivo acima de 2 MB abre metadados e link, sem baixar corpo.
- Nomes próprios KBLX nas classes/ids novos, tokens ORBE v17 `--bk` e `--kblx-texto`, sem bg/fg.
- JS da camada conferido com `node --check`, JSON válido, contagem 6.948 confere com inventário.

## Limites de tamanho e verdade
- Código integral de 714 MB não embutido no portal; dados da aba são metadados e o código vem sob demanda da origem.
- Árvore local lida pelo motor não prova igualdade byte a byte com o remoto atual; arquivo ausente ou divergente na origem aparece nomeado no modal, metadados do motor preservados.
- AST profundo só Python no scan; demais linguagens por inventário, hash, arestas e código sob demanda.

## Checklist
- [x] Salvamento inventariado local, saídas, zip, árvore, publicado e não publicado nomeados
- [x] Aba nova append-only, abas existentes e index anterior preservados
- [x] 6.948 buscáveis, JSON sob demanda, paginação 200, modal código/metadados
- [x] ORBE v17, nomes KBLX, JS e JSON conferidos
- [ ] Publicação e leitura Pages registradas no relatório final da entrega
