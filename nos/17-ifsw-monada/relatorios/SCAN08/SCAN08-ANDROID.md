# Hannah Metalux · SCAN 08 · Teste manual no Redmi

**Estado: NOT_RUN no aparelho físico.** Resultado em emulador não preenche esta ficha.
Use uma sessão de teste, sem dados pessoais. Não grave login, não capture HAR e não publique URLs com query string.

1. **AND-01 · Abertura.** No Chrome Android, testar separadamente o domínio próprio e o GitHub Pages. Abrir primeiro em aba anônima e repetir em aba normal. Registrar URL sem parâmetros, versão do Chrome, Android, rede, tempo até o primeiro quadro útil, estado da splash e eventual HTTP exibido. Não tratar 403 do ambiente remoto como falha confirmada no Redmi.
2. **AND-02 · Navegação.** Em cada edição, tocar Infodose Splash / Workspace; esperar “Seu workspace”; voltar para Introdução.md. Girar o aparelho e repetir. Esperado: iframe correto e controles acessíveis.
3. **AND-03 · Vault e persistência.** Em perfil de teste, usar apenas um Markdown sintético, sem dados reais. Importar, verificar título e conteúdo, recarregar e abrir de novo. Registrar separadamente importação, restauração e manutenção da aba ativa.
4. **AND-04 · Som.** Acionar Play, TTS, SFX e Parar por gesto explícito. Registrar cada controle, se houve som e se parou ao trocar de aba. Não confundir ícone ativado com áudio ouvido.
5. **AND-05 · Conta.** Conferir visibilidade/teclado. Testar autenticação só com conta de teste e consentimento, fora de qualquer gravação. Não copiar senha, token ou tela de conta. Sem conta, marcar NOT_RUN.
6. **AND-06 · Ponte.** Verificar na base e na edição triádica se uma ação sintética produz o mesmo resultado visível, sem acionar workflows. Se não houver caso de teste seguro, marcar NOT_RUN; navegação do iframe não prova equivalência da ponte.

Ficha por execução: ID | data/hora BRT | edição e SHA do HTML | Android/Chrome | rede | ação | esperado | observado | PASS/FAIL/BLOCKED/NOT_RUN | evidência sanitizada.

Para logs: manter só status, etapa, tempos, classes de erro e nomes públicos do inventário. Remover headers, cookies, corpo, parâmetros, fragmentos, e-mails e conteúdo de storage. Em capturas, cortar campos pessoais e a barra de endereço quando contiver parâmetros.
