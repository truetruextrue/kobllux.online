# LEITURA · Motor AST organizado no RUN · 2026-12-13

## Hierarquia provada no código
Gerador `ferramentas/kobllux_bootloader_ast.py` (38.167 B) é o início da catalogação; runtime `bootloader_ast.py` (12.955 B) lê o resultado sem executar; `gerar_codex_fluxo.py` (5.978 B) fecha fluxo CODEX. Nenhum código alterado: 8 cópias byte a byte com sha256 igual ao original, ver hashes_copias.json.

## Onde organizou
RUN local `MOTORES/motor-ast-room/` com bootloader, ferramentas/, manifestos/, blueprint e catálogo. Publicação em nó novo do kobllux.online, append-only.

## Teste
- Árvore pequena criada para teste, 5 arquivos/2 pastas: scan com knowledge dos apps gerou 69 arestas curadas sem endpoint, provando que knowledge é específico dos apps; sem knowledge, 0 arestas, py_ok 2/2, árvore com AST de main.py e modulo/aux.py, 2 adendos, manifesto. Leitura/mapa/adendo provados.
- Repositório local já clonado `minuz`: scan 35 arquivos/19 pastas incluindo .git, 1 duplicata, py_ok 1/1, 19 adendos em saída separada, original intacto. Lição: catalogação dos 239 deve excluir .git na árvore de entrada ou clonar sem histórico, sem alterar o motor.
- Runtime `bootloader_ast.py ast` na árvore teste: main.py 29 nós, iniciar(); aux.py 5 nós, valor(); assinaturas estruturais geradas.

## Limites
AST profundo é Python; outras linguagens entram por inventário/hash/resumo, não parse completo. Knowledge dos apps não serve genérico. `--write-readmes-into` modifica alvo e fica desligado. Catalogação dos 239 ainda não rodada, é o próximo lote.
