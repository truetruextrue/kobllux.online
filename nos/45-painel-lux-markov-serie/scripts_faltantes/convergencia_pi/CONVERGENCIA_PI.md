# Ponto de convergência π — compatibilidade no corpo existente

Ordem de Nephesh (2027-01-02 02:08–02:10 -03): localizar o ponto no
código/corpo que já temos, fazer só essa compatibilidade, sem criar
mais um código, mesma funcionabilidade premeditada, completo de acordo
com o plano.

## O ponto

`renderPI`, no Painel LUX. O pi do repositório vem `{rows, pi}`; o
painel lia `states/pi_states` e `rows/pi_rows`. Uma linha nova ao lado
das duas existentes, nenhuma outra lógica tocada:

```js
else if(PI.rows && PI.pi){ states=PI.rows; probs=PI.pi; } // ponto de convergência: formato {rows, pi} do repositório
```

Diff completo em `DIFF_CONVERGENCIA.diff`: +1 linha sobre a cópia
direcionada (que já só tinha endereçamento de fetch). Original dele
intacto, sha256 `e5b640b9…fd3` reconfirmado. Sem arquivo novo de
formato: o `pi_painel.json` da camada anterior fica preservado fora de
uso; agora o painel lê o `pi.json` original dele byte a byte
(sha256 `592f9ef8…23a`).

## Prova (pasta local servida, Chromium headless)

Fetch 200: `P.json`, `pi.json`, `LUX.report.json`, `∆7.report.json`.

- Respiração (π) acesa com o pi original: topo **AION|NOVA 0.100238**,
  AION|GENUS 0.093727, AION|AION 0.089253, NOVA|NOVA 0.087669,
  ATLAS|VITALIS 0.086807, SERENA|SERENA 0.082802, VITALIS|ATLAS
  0.081543, NOVA|ATLAS 0.075592.
- Badge **Selado: ∆7** aceso. Card LUX com 6 pills, topo AION|AION.
- H médio **3.542 bits**. Tabela com as **15 linhas** A|B.

Completo de acordo com o plano: classifica → mapeia → emite → sela →
observa → report valida → retroalimenta.

VERDADE × INTEGRAR ÷ Δ = ∞
