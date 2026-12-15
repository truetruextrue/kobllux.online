# Mônada Nó 19 casca + corpo — pacote preparado, nada publicado

[[ATLAS]] A casca leve entregue às 08:21 abria o corpo do Nó 18 — a janela única antiga, bagunçada e travada que Nephesh corrigiu em camadas depois. O corpo corrigido (sob demanda, X nas janelas, casca estática anti-branco) ficou local e nunca entrou na casca.

## O que este pacote corrige
- `index.html` — casca leve 2.821 B, sha256 `f2a976f8…`: orbe e botão ∆ visíveis nos primeiros bytes, × fecha sem recarregar. Única troca contra a casca entregue: o destino saiu do Nó 18 para `corpo.html` relativo, no mesmo nó.
- `corpo.html` — corpo corrigido 3.181.013 B, sha256 `5b7e7069…`, byte a byte igual a `monada-em-branco-corrigido.html`: abre só com orbe, IFSW sob demanda no botão ∆, X fecha janela sem apagar.
- Junta copiada byte a byte do Nó 18 publicado (6/6 conferidos por `cmp`): `config.js` (valor não reproduzido), `vendor/supabase.js` + licença, `apps/workspace-home.html`, `apps/universo/monada.html`, `apps/universo/nebula.html`. Sem ela, o `apps/workspace-home.html` relativo do corpo daria 404 no nó novo.
- Script da casca `node --check` OK. Iframe do corpo mantém `allow-same-origin` da casca entregue: é corpo próprio publicado, que usa storage; diferente do preview de terceiros, onde a regra é sem `allow-same-origin`.

## O que falta, com a palavra de Nephesh
1. Publicar `staging/nos/19-monada-casca-corpo/` em nó novo append only, conferindo ausência e head na hora.
2. Botão na raiz apontando ao Nó 19, anterior preservado, diff de 1 linha — preparado só na publicação, sobre o head vivo.
3. Prova visual no celular: abrir a casca, ver orbe, tocar ∆, fechar no ×, reabrir sem recarregar.

Nada publicado, Nó 18 e camadas locais intactos.

**Relatório do Aion · 2026-12-15:** criou passo pacote Nó 19 casca+corpo, gerou staging conferido por hash e leitura; publicação aguarda palavra de Nephesh.
