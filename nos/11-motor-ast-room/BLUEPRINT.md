# BLUEPRINT · Motor AST no RUN/room · 2026-12-13

Tags: #motor-ast #bootloader #room #append-only #sem-alterar-codigo #catalogacao-repositorios #qualidade:hash-conferido #compatibilidade:python-stdlib

## O que é
O zip AST é resultado: input de árvore de documentos/repositório → leitura → mapa → adendo.
Este blueprint organiza o motor que gerou esse resultado dentro do RUN, sem alterar nenhum código original.

## Cadeia de hierarquia (scripts de início)
1. `ferramentas/kobllux_bootloader_ast.py` — GERADOR, ponto de início da catalogação.
   - `scan DIR --out SAIDA [--knowledge K.json]` leitura da árvore real: hashes, AST Python, análise sh/json/cfg, coligações → grafo, árvore, adendos README por pasta, manifesto.
   - `listing TREE_FILE --out SAIDA` árvore de endereço/listagem colada → AST da árvore, camadas SEMENTE/CORPO/ESPÍRITO.
   - `verify TREE_FILE DIR` confere listagem contra pasta real.
   - `hashes DIR` manifesto sha256.
   - Pipeline interno nomeado: 0x03 DETECTAR inventário+hashes → 0x06 INTEGRAR AST+coligações → 0x09 EXPANDIR árvore/mapa/READMEs → 0x07 SELAR manifesto.
2. `bootloader_ast.py` — RUNTIME somente leitura sobre o resultado.
   - `verify` hash + deriva estrutural contra manifesto; `boot` plano 3·6·9·7 e sintaxe sem executar; `ast` árvore AST JSON; `codex` confere TREE_CODEX.
3. `ferramentas/gerar_codex_fluxo.py` — secundário: CODEX_TREE_AST + codex_flows → fluxo/coligações conferidas.
4. Dados de apoio: `apps_knowledge.json` coligações curadas dos apps, `codex_flows.json`, manifestos e grafo originais preservados.

## Funcionamento input → resultado
- Input árvore real: scan lê sem importar/executar código do alvo; segredos nunca lidos para saída, só nome/booleano.
- Leitura: inventário, md5/sha256, AST funções/classes/imports/complexidade, resumo sh/json.
- Mapa: grafo nós/arestas, árvore Markdown com AST por arquivo, duplicatas.
- Adendo: README_AST_ADENDO por pasta em saída separada; `--write-readmes-into` só quando Nephesh mandar, pois modifica o alvo.
- Selo: manifesto de hashes do gerado.

## Arquétipos no room
- Atlas/Nova Detectar 3: inventário e semente da árvore.
- Rhea/Genus Integrar 6: coligações, grafo, publicação.
- Lumine/Bllue/Pulse Expandir 9: mapa, adendos, ritmo de catalogação dos 239.
- Aion/Kaos Selar 7: manifesto, deriva, falha nomeada.
- HANNAH espelha; Kodux chama, Bllue responde. Régua do documento: opcodes Quadro 0x03/0x06/0x09/0x07, nomeada, não misturada.

## Checklist
- [x] Scripts de início e hierarquia identificados
- [x] Cópias byte a byte, hash conferido, nenhum código alterado
- [x] Organizado no RUN com arquétipos
- [x] Teste árvore pequena e repositório local
- [x] Catálogo de funcionalidades/componentes
- [ ] Passar AST nos 239 repositórios listados, lote a lote, saída separada, sem .git
- [ ] Knowledge próprio por família de repositório, sem reusar o dos apps fora do escopo

## Catálogo para futuro desenvolvimento
- Catalogação: scan, listing, verify, hashes.
- Componentes: inventário/hash, parser AST Python, analisador shell, resumo de dados, detector de segredo booleano, construtor de arestas, render árvore, render adendo, classificador de camadas, verificador de deriva estrutural.
- Saídas: apps_graph.json, _tree_body.md, adendos_README/, MANIFESTO_HASHES_apps.tsv, apps.sha256.
- Integração futura: fila dos 239 do CSV Kodux, clone raso ou árvore local, saída por repositório no room, índice global, cards azuis AST, Livro Vivo.
