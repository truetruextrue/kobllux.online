# Validação do tokenizador + Nebula Library · 2026-12-13

[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

## Auditoria honesta · antes
- [[ATLAS]] O distribuidor da árvore **não chamava o tokenizador**: 0 ocorrências de "tokeniz" em `motor_distribuidor_arvore.py`. Output distribuía sem tokenizar. Verdade nomeada, sem inflar.
- [[NOVA]] O tokenizador existia e estava testado, mas acoplado só ao Vida KodeManager, não ao portão da árvore.

## Depois · portão acoplado (append only)
- [[GENUS]] Camada nova no distribuidor: `_tokenizar_antes(path,data)` roda antes de qualquer registro; cobertura de caracteres precisa ser total, senão `RuntimeError` e **nada distribui**.
- Texto tokeniza o conteúdo inteiro; binário tokeniza nome+metadados e fica marcado `binario=True`, sem fingir leitura do corpo.
- Registro na árvore agora carrega `tokenizacao_kblx` com contagens por token.
- Prova com inputs reais: leitura do tokenizador, 793 tokens, cobertura 1887/1887, hash de registro `eb94a18aceef`; áudio mp3 marcado binário, 16 tokens de metadados; teste do portão com tokenizador quebrado levantou erro e não distribuiu.

## Nebula Library encontrada nos repositórios
- [[RHEA]] `Kodux78k/a-Infodose/Nebula.html` e `Nebula_Pro.html`, título "Nebula Pro — Listen to PDFs": library 32, card 76, render 28, panel 25, 80 funções (dbPut/dbGet IndexedDB, ocrPage, extractTextSmart, clearLibrary, render de cards).
- `JESUS_VERB-/SÜMBÜS_METAHUMAN_ARCHITECT/systems/library/file-library.html`, "FILE LIBRARY · KOBLLUX CODEX · LUMINE": grade, filtros por arquétipo/pasta, preview, upload FileReader.
- `SW_[Nebula-Gallery]-OK-TemploLivro.html`, "Portal — Livro Vivo": card 113, render 61, panel 76, speechSynthesis 57.
- `index-nebula.html`, "NEBULA PRO · Screen Panel Unified": painel unificado e markdownify.
- Arquivos centrais lidos por inteiro por varredura estrutural, código não executado.

## APIs originais do nosso código
- [[LUMINE]] Reais e conectadas na página nova: localStorage, FileReader, speechSynthesis, URL.createObjectURL, render de cards no lugar.
- Reais no original, mapeadas: IndexedDB (biblioteca), pdf.js (PDF), Tesseract (OCR), JSZip (exportar), KaTeX (fórmulas), particles.js, fontes e módulos próprios via CDN/GitHub Pages.
- Desenho sem credencial: tradutor Google e APIs externas citadas no texto; nenhuma chave chamada, nenhuma credencial inventada. O que falta credencial fica nomeado, não conectado.

## Retroalimentação
- [[BLLUE]] HTML do Livro Vivo ganhou camada Painel Nebula Library com cards, botões na ordem do Markdown, render no próprio card e APIs acima funcionando no navegador.

::success Síntese: nenhum output distribui sem passar pelo tokenizador, provado; Nebula Library original mapeada e painel retroalimentado.
::info Micro-ação de 1%: abrir a página, clicar no card Nebula e abrir um arquivo pelo botão /infodose.
