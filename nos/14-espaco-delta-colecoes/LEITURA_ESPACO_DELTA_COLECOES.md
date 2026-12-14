# Espaço Delta · coleções da varredura — 2026-12-14

Ideia de Nephesh (04:06): varredura do repositório vira coleções no topo
do card Espaço Delta, visão geral. Clicou Nebula, aparecem cards e
componentes Nebula; clicou Livro Vivo, aparecem os códigos Livro Vivo do
mesmo jeito, no mesmo card grande Espaço da Mente com i/∆.

## Coleções e contagens reais (mapa AST Kodux78k/a-Infodose, 6.948 arquivos)
- VISÃO GERAL · 6.785 não binários, representantes de cada coleção
- NEBULA · 82 (nome/path contém nebula)
- LIVRO VIVO · 8 (livro vivo / livro_vivo / livrovivo no path)
- HTML · 2.219 · PYTHON · 132 · CÓDIGOS · 4.092 · DOCUMENTOS · 434
- TODOS AST · 6.785

Critério nomeado: o mapa AST guarda path/kind/ext/bytes/sha256, sem
título; coleção é por nome/path. Título dentro do corpo não entra nesta
contagem.

## Como funciona
- Pills existentes no topo do carrossel, deslizando lateral no celular.
- Card grande igual, preview vivo fila FIFO 3, i riqueza
  classes/ids/funções/hash/tags, ∆ modal preview e código completo sem
  corte, Git secundário. Sem grade nova, sem linhas, mesmo CSS.
- Amostra real embutida: 6 Nebula + 6 Livro Vivo, gzip/base64, SHA-256
  conferido 12/12 contra o mapa, badge EMBUTIDO, renderiza no anexo sem
  fetch. Metadados dos primeiros 24 de cada coleção embutidos como
  fallback nomeado; fetch raw→jsDelivr→Statically traz a varredura
  inteira e o código dos demais, timeout 12s, erro nomeado.
- Teto nomeado: 24 cards por coleção no carrossel, preferindo até 300 KB.

## Limites
Sem navegador real neste teste: prova visual é abrir no celular e tocar
NEBULA e LIVRO VIVO. Parse do i é regex com tetos, não AST profundo.
Nada publicado.
