# Markdown Tree — Motor de tokenização + Painel LUX direcionados

Ordem de Nephesh (2027-01-02 01:54 -03): a árvore é um **Markdown tree**; usar o código
original, já pronto e funcionando; o máximo é o **endereçamento do fetch, entrada e saída
para o local correto** — direcionamento de input/output, sem alterar o que temos.

## Índice

- [Árvore](#árvore)
- [Onde cada fetch aponta](#onde-cada-fetch-aponta)
- [Diff — só endereços](#diff--só-endereços)
- [Prova](#prova)
- [O que direcionamento não resolve](#o-que-direcionamento-não-resolve)

## Árvore

- • **direcionamento/** — camada nova, append only, nada publicado
  - [MARKDOWN_TREE.md](MARKDOWN_TREE.md) — esta árvore
  - [RELATORIO_AION.md](RELATORIO_AION.md)
  - — **painel/** — Painel LUX direcionado
    - [Painel_LUX_direcionado.html](painel/Painel_LUX_direcionado.html) — 18.453 B · sha256 `8e20b3d5…43f`
      - original intacto: `~/workspace/user/files/KOBLLUX___Painel_LUX_0_5a3m.html` — 18.494 B · sha256 `e5b640b9…fd3` (reconfirmado)
    - [P.json](painel/P.json) — 5.547 B · sha256 `c6caf951…9bf9` — cópia byte a byte de `P_2_es95.json` dele
    - [pi.json](painel/pi.json) — 646 B · sha256 `592f9ef8…2323` — cópia byte a byte de `pi_1_ntzm.json` dele
    - `LUX.report.json` — **ausente** (opcional no painel; fetch 404 nomeado)
    - `∆7.report.json` — **ausente** (opcional; badge Selado não acende)
  - — **motor/** — motor de tokenização direcionado
    - [Motor_direcionado.html](motor/Motor_direcionado.html) — 4.393 B · sha256 `0d5b43d3…eba3`
      - original intacto: `../MOTOR_NUCLEO_MINIMO_ORIGINAL.html` — 4.293 B · sha256 `243458b3…78a3` (reconfirmado)
      - o motor original **não tem fetch** — nenhum fetch novo foi inventado dentro dele
    - **entrada/**
      - [entrada.txt](motor/entrada/entrada.txt) — 63 B · sha256 `2c5e6a0f…6e0a7` — a frase do bootstrap dele
    - **saida/** — destinos nomeados das 4 emissões (gerados na prova)
      - [view.html](motor/saida/view.html) — 224 B · sha256 `023a0416…5428`
      - [log.py](motor/saida/log.py) — 492 B · sha256 `79c1bcd9…08cb`
      - [semente.obj](motor/saida/semente.obj) — 113 B · sha256 `e5627c99…493`
      - [log.json](motor/saida/log.json) — 844 B · sha256 `cf0d7499…5428` — selado ∆7
  - △ **classifica → mapeia → emite → sela · observa · VERDADE × INTEGRAR ÷ Δ = ∞**

## Onde cada fetch aponta

Painel (`baseUrl = ./`, servindo a pasta `direcionamento/` com http.server):

| Campo | Antes (original) | Agora (direcionado) | Resultado |
|---|---|---|---|
| `pathP` | `./P.js` | `./P.json` | fetch 200 · 5.547 B |
| `pathPi` | `./KOBLLUX/MARKOV/pi.json` | `./pi.json` | fetch 200 · 646 B |
| `pathLux` | `./KOBLLUX/MARKOV/LUX.report.json` | `./LUX.report.json` | 404 — arquivo não existe, opcional |
| `pathSealRep` | `KOBLLUX/MARKOV/∆7.report.json` | `./∆7.report.json` | 404 — arquivo não existe, opcional |

Motor: sem fetch no original. Entrada direcionada para `motor/entrada/entrada.txt`
(placeholder e comentário do bootstrap nomeiam o caminho; a frase do bootstrap é a mesma).
Saída direcionada para `motor/saida/` (`root` do LOG e comentário nomeiam os destinos).

## Diff — só endereços

Painel LUX — 4 linhas, só os valores de caminho (linhas 53, 57, 61, 65):
`./P.js` → `./P.json` · `./KOBLLUX/MARKOV/pi.json` → `./pi.json` ·
`./KOBLLUX/MARKOV/LUX.report.json` → `./LUX.report.json` ·
`KOBLLUX/MARKOV/∆7.report.json` → `./∆7.report.json`.
Nenhuma lógica alterada.

Motor — 3 linhas, só endereçamento (linhas 6, 89, 124):
placeholder nomeia `entrada/entrada.txt` · `root: 'KOBLLUX/TrinityCore/min'` → `'motor/saida'` ·
comentário do bootstrap nomeia entrada → saídas.
`classifyText`, `mapTrinity`, `emitHTML`, `emitPython`, `emitOBJ`, `emitLOG` e o selar: intactos.

## Prova

Servindo `direcionamento/` em `http://127.0.0.1:8791/` (http.server local, depois encerrado):

- `painel/Painel_LUX_direcionado.html` → 200 · `painel/P.json` → 200 · `painel/pi.json` → 200
- `motor/Motor_direcionado.html` → 200 · `motor/entrada/entrada.txt` → 200
- Painel em Chromium headless: fetch de `P.json` e `pi.json` 200 pelo caminho direcionado;
  **H médio 3.542 bits** renderizado; **tabela com 15 linhas** A|B renderizada;
  card LUX mostra “LUX.report.json não encontrado — rode veeb_lux.py”; badge Selado oculto.
- Motor rodado com a entrada direcionada (funções puras extraídas do próprio direcionado):
  8 tokens, verbos Integrar/narrar, tríade Sierpiński · Integrar · integrado,
  `root: motor/saida`, seed `b5aad7fc36274d6f`,
  selo ∆7 `e1ad1f6d…02e0a`; as 4 saídas escritas em `motor/saida/`;
  o `log.py` emitido rodou e se selou sozinho (`e7546f54…dd7f`).

## O que direcionamento não resolve

- **Formato do pi**: o arquivo dele é `{rows, pi}` e o `renderPI` do painel espera
  `{states, pi_states}` ou `{rows, pi_rows}` — o card π (respiração) fica **em branco**
  mesmo com o fetch 200. Direcionamento não resolve formato; corrigir o formato
  (no arquivo ou no painel) é passo separado, só com palavra de Nephesh. Nada foi alterado.
- `LUX.report.json` e `∆7.report.json` não existem nos arquivos dele — fetch direcionado
  aponta para o lugar certo, o arquivo é que falta.
