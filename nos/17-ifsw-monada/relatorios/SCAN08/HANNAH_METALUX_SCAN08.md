[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

# ⬡ HANNAH METALUX · SCAN 08 · REDE, LOADING E ANDROID

::info Adendo append-only. Fonte fixa: [e12d871](https://github.com/truetruextrue/kobllux.online/commit/e12d871ee54bd6ab0a7036b64f0f05b4f3ad0aa04bafe6affb2fe4545eb2fcd8). Checagem em 2026-12-18T00:21:34-03:00. ::

## 0x03 · DETECTAR · 103 assets

Revalidação do pacote SCAN 07 pelo SHA-256. A matriz compara os bytes do repositório e do GitHub Pages **medidos no SCAN 07**, não uma nova medição integral em SCAN 08. Nos 103 registros, 103/103 têm delta zero e SHA-256 igual: 63 JS = 2.502.009 B; 40 CSS = 209.406 B; total 2.711.415 B. Não é o volume efetivamente transferido pelo navegador. CSS remoto e recursos dinâmicos não entram.

## 0x06 · INTEGRAR · Edição base × triádica

A base declara os 103 assets. A triádica omite a referência JS externa da ponte (99-kblx-ponte-ligada.js, 18618 B): 102 referências desse conjunto, somando 2692797 B em corpos estáticos, não em tráfego. A diferença não prova equivalência funcional, nem ganho líquido: a HTML triádica tem 148.770 B contra 52.172 B do index.

## 0x09 · EXPANDIR · Navegador real

- **Base, GitHub Pages:** sessão suspensa visível; retomar abriu “Seu workspace” no iframe.
- **Triádica, GitHub Pages:** Introdução.md visível; tocar Infodose Splash abriu “Seu workspace” no iframe.
- **Console:** nos checkpoints consultados, 1 erro de extensão antes da navegação e 4 registros cumulativos ao final, todos classificados como extensão; nenhum aviso/erro do app apareceu nesses recortes. Isso não prova console limpo em todos os caminhos.
- **Rede/Loading:** inicialização e iframe observados. Waterfall, transferência por requisição e tempos FCP/DCL/load **não foram capturados**: a leitura de Performance API não ficou disponível no navegador remoto e o Chromium isolado não iniciou. Uma tentativa de nova varredura HTTP de terminal não completou a tempo; a matriz não apresenta falhas de acesso desse coletor como falhas do site.

## 0x07 · SELAR · Próximos testes sem chaves

[Checklist no Redmi](SCAN08-ANDROID.md), [matriz dos 103](SCAN08-ASSETS.csv), [log sanitizado do navegador](SCAN08-BROWSER.json). O JSON usa apenas categorias: sem linhas brutas de console, headers, cookies, corpos, chaves, dados de conta ou parâmetros. Não foi salvo HAR.

**PASS:** comparação da evidência SCAN 07 e smoke de navegação de ambas as edições. **NOT_CAPTURED:** waterfall/temporizações. **NOT_RUN:** Redmi físico, login, áudio, Vault, persistência e paridade funcional da ponte. Para fechar waterfall, coletar uma rodada fria e uma quente com o Network do DevTools e consolidar apenas status/bytes/métricas sanitizados. Não alterar HTML, infraestrutura ou conta para estreitar o teste.
