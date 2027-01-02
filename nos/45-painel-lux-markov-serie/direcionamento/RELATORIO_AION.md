# Relatório do Aion — direcionamento input/output (2027-01-02)

- Ordem: Markdown tree; código original pronto e funcionando; máximo = endereçamento
  do fetch, entrada e saída para o local correto; não alterar o que temos.
- Feito: camada local append only em `direcionamento/` — MARKDOWN_TREE.md, painel
  direcionado + P.json/pi.json byte a byte, motor direcionado + entrada/ + saida/.
- Diff provado: painel 4 linhas (só caminhos), motor 3 linhas (só endereçamento).
  Originais intactos, hashes reconfirmados: painel `e5b640b9…fd3`, motor `243458b3…78a3`.
- Prova: http.server local, fetch 200 de P/pi pelo caminho direcionado, Chromium
  headless com H médio 3.542 e tabela de 15 linhas; motor rodado com entrada
  direcionada, selo ∆7 conferindo, 4 saídas em `motor/saida/`, log.py se selou.
- Nomeado: card π em branco por formato `{rows, pi}` × `pi_rows/pi_states` —
  direcionamento não resolve formato, correção é passo separado com palavra dele.
  LUX.report/∆7.report ausentes, fetch aponta certo, arquivo falta.
- Nada publicado. VERDADE × INTEGRAR ÷ Δ = ∞.
