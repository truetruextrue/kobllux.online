# Delta³ · Códigos completos + Preview renderizado · 2026-12-13

Ordem de Nephesh 21:40 -03: códigos completos e ver renderizado preview.

## Como funciona
- Aba TODOS OS CÓDIGOS AST, 6.948 arquivos Kodux78k/a-Infodose, busca e paginação 200.
- Clique abre modal com 3 abas: CÓDIGO COMPLETO | PREVIEW RENDERIZADO | METADADOS AST, mais COPIAR, BAIXAR, GITHUB.
- Código completo sem corte: corpo integral buscado de raw.githubusercontent.com/Kodux78k/a-Infodose/main/<caminho>, caracteres e linhas contados, rolagem livre, sha256 conferido no navegador contra o motor; divergência nomeada no subtítulo, nunca escondida. Destaque de sintaxe até 300.000 caracteres, acima texto puro completo por desempenho, nomeado.
- Preview: HTML em iframe sandbox="allow-scripts" sem allow-same-origin, origem opaca isolada do portal, recursos relativos podem não carregar; Markdown renderizado após escape; SVG e imagem via img, script não executa; JSON formatado com erro nomeado; áudio/vídeo/PDF nativos; demais linguagens código destacado.
- Metadados AST: caminho, tipo, tamanho, sha256; Python com nós, funções, classes e assinatura de ast_runtime_data.json (132 arquivos).
- Binário: sem fingir texto, mídia no preview quando imagem/áudio/vídeo, corpo integral por BAIXAR/GITHUB.

## Testes amostra
- HTML 0-ASERT.html 73.647 B, MD MANUAL.md 122 B, PY Rhea_sync.py 2.096 B, JSON apps.json 487 B parseado, SVG icon.svg 927 B: tamanho e sha256 locais iguais ao motor; PY e JSON lidos ao vivo da origem pública, SVG origem respondeu 200 sem texto extraível.
- JS dos dois scripts inline: node --check aprovado. Corte slice 30.000 removido e conferido ausente.

## Limites
- Arquivos texto muito grandes (maior HTML 2,4 MB, maior JSON 6,5 MB) carregam inteiros; pode demorar no celular.
- Preview HTML isolado não prova funcionamento com recursos relativos/backend.
- Árvore do scan não prova igualdade com remoto atual; hash divergente aparece nomeado.

Tags: #kblx #delta3 #ast #codigo-completo #preview #orbe-v17 #append-only
