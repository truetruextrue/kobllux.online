# Scripts faltantes — veeb_lux.py · LUX.report.json · ∆7.report.json

Ordem de Nephesh, 2027-01-02 02:05 -03: os scripts que faltam pode escrever,
com o título de forma correta, ponto em simbologia, não “ponto” em escrita
verbal alfabética: **veeb_lux.py**, **LUX.report.json**, **∆7.report.json**.

Camada nova, nomeada como nova. Não é o original perdido: é o faltante
reescrito a partir do contrato que o Painel LUX original dele declara no
próprio código (`KOBLLUX___Painel_LUX_0_5a3m.html`, sha256 `e5b640b9…c2fd3`).
Originais intactos.

## Contrato lido no painel original

- `entropyBits(row)`: H = −Σ p·log2(p + 1e-12), p > 0
- `clarityFromRow(row, n)`: clareza = 1 − H / max(log2(max(2, n)), 1)
- `renderLUX`: lê `LUX.report.json` → `top_rows_lux[{row, clarity, purity, lux}]`,
  mostra os 6 primeiros; sem arquivo: “LUX.report.json não encontrado — rode veeb_lux.py”
- Badge “Selado: ∆7”: acende se `∆7.report.json` existir e for JSON válido
- `renderPI`: lê `pi.json` em `{states, pi_states}` ou `{rows, pi_rows}`

Definições desta camada, nomeadas: pureza Π = max da linha; lux = clareza × pureza.

## Rodado de verdade sobre os JSON dele

`python3 veeb_lux.py .` sobre `P.json` (15×12, ordem 2) e `pi.json` dele,
byte a byte da pasta direcionada:

- H médio **3.542283 bits** · clareza média **0.011905** (~1,19%)
- Topo LUX: **AION|AION** C 0.021778 · Π 0.133333 · LUX 0.002904
- Segue ATLAS|ATLAS (LUX 0.002523); depois AION|NOVA, NOVA|NOVA,
  NOVA|ATLAS, ATLAS|VITALIS (LUX 0.001647 cada)
- `seal_sha256` do ∆7.report.json: `195bb78c5f830ce8c3e56a6f9ea3b3d9c6068065de9c5b8a9c019a87a88c1897`
- Hashes no selo: P.json `c6caf951…9bf9`, pi.json `592f9ef8…2323a`,
  LUX.report.json `07e4fb8d…ee76`, pi_painel.json `0a4e9094…001e`

Leitura: matriz quase uniforme, clareza baixa é da foto de maio dele,
não defeito do painel nem do script.

## Validação no painel direcionado

Servindo `painel_validacao/` localmente, fetch 200 de P.json, pi.json,
LUX.report.json, pi_painel.json e ∆7.report.json. Chromium headless,
DOM depois do load:

- Badge **Selado: ∆7 aceso** (classe `hidden` removida)
- Card LUX aceso: **6 pills** LUX, primeira AION|AION
- H médio na tela: **3.542**
- Card π **branco** com o `pi.json` original dele (`{rows, pi}`),
  como já nomeado: formato, não endereço
- Com `pi_painel.json` (camada nova ao lado, `{rows, pi_rows}`, só o
  endereçamento do campo pathPi trocado numa cópia de validação,
  diff de 1 linha), a respiração acende: AION|NOVA 0.100238,
  AION|GENUS 0.093727, AION|AION 0.089253, NOVA|NOVA 0.087669,
  ATLAS|VITALIS 0.086807, SERENA|SERENA 0.082802, VITALIS|ATLAS 0.081543,
  NOVA|ATLAS 0.075592

## Arquivos desta camada

- `veeb_lux.py` — o script faltante, camada nova
- `LUX.report.json` — gerado, formato exato do renderLUX
- `∆7.report.json` — selo sha256 dos arquivos e do report
- `pi_painel.json` — pi dele no formato do renderPI, ao lado, original intacto
- `P.json` · `pi.json` — cópias byte a byte dos dele, entrada da prova
- `painel_validacao/` — painel direcionado + reports, prova servida
- `SCANNER_HISTORICO.md` — onde está o scanner nosso e a fórmula espelhada
- `RELATORIO_AION.md`

VERDADE × INTEGRAR ÷ Δ = ∞
