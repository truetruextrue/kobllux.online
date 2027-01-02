# Plano de subida — ERAS_HORAS_FORMAS via zip no Drive

Palavra de Nephesh (2027-01-02 03:12 -03): a árvore está no local dele, quase 1 GB, delimitação para subir direto; ele pode subir o zip no Google Drive e nós descompactamos dentro do GitHub.

## Protocolo ao chegar o zip

1. Localizar o zip no Drive, baixar, registrar bytes e sha256.
2. Conferir contagem contra a tree: 24 directories, 654 files; divergência nomeada, nada apagado.
3. Descompactar em cópia isolada, inventário arquivo a arquivo com hash.
4. Publicar append only na malha em série em lotes (binários .b64, ~3 MB/envio provado; quase 1 GB = muitos envios, fila retomável por log, cartão GitHub por envio).
5. README linkado por pasta (script kobllux_readme_generator.py), index.json central, links commit+preview por arquivo.
6. Cópia completa no privado VERDADE-INTEGRAR-.

Estado agora: inventário publicado; conteúdo aguarda zip no Drive.

VERDADE × INTEGRAR ÷ Δ = ∞
