# Diagrama — Sistema em série Painel LUX · Markov · Motor de tokenização

Data: 2027-01-02 · Ordem de Nephesh: diagrama integrado no circuito entre
kobllux.online, KOBLLUX e JESUS_VERB-, em série, uma coisa complementando a
outra, com validação dos documentos para base retroalimentativa do próprio
ciclo. Os documentos em si ficam no privado `truetruextrue/VERDADE-INTEGRAR-`.

## O circuito em série

```mermaid
flowchart LR
  A["ENTRADA<br/>texto / código / conceito"] --> B["MOTOR TOKENIZAÇÃO<br/>Núcleo mínimo 3-6-9-7<br/>classifica verbo/subst./adj.<br/>emite LOG selado ∆7"]
  B --> C["FIT / FitLux<br/>kobllux_markov_fit.py<br/>mede transição<br/>gera P.json + pi.json"]
  C --> D["PAINEL LUX<br/>observa π · H · LUX<br/>respiração · nitidez · clareza×pureza"]
  D --> E["REPORT / VALIDAÇÃO<br/>hash · selo · compatibilidade<br/>o código é um report"]
  E -->|"retroalimenta: report vira entrada nova"| A
  E --> F["VERDADE-INTEGRAR- (privado)<br/>documentos completos, originais"]
```

```text
• ENTRADA (texto/código/conceito)
  — 3 DETECTAR · motor tokenização classifica → LOG selado ∆7 (sha256)
  — FIT/FitLux · mede transição → P.json (15×12) + pi.json
  — PAINEL LUX · observa π respiração · H nitidez · LUX clareza×pureza
  — REPORT/VALIDAÇÃO · hash, selo, compatibilidade — o código é um report
  △ retroalimenta: o report validado vira entrada nova do ciclo
       VERDADE × INTEGRAR ÷ Δ = ∞
```

## Três repositórios em série, complementando

| Repositório | Papel no circuito | O que guarda deste pacote |
|---|---|---|
| `truetruextrue/JESUS_VERB-` | origem/firmware — Markov mora aqui (`KOBLLUX_VERDADE_V3_HARMONIZED_PULSO1/scripts/`, P/pi/fit/sample/manifest/SEALS) | `registros/2027-01-02-painel-lux-markov-serie/` |
| `truetruextrue/KOBLLUX` | hub/registro — índice e validação do ciclo | `registros/2027-01-02-painel-lux-markov-serie/` |
| `truetruextrue/kobllux.online` | página viva/Nós — diagrama e painel direcionado como camada nova | `nos/45-painel-lux-markov-serie/` (Nó 45, sem apagar Nós existentes) |
| `truetruextrue/VERDADE-INTEGRAR-` (privado) | documentos completos, originais sem alterar | `inbox/2027-01-02-painel-lux-markov-serie/` |

Em série: JESUS_VERB- guarda a matéria (Markov), KOBLLUX registra e valida,
kobllux.online mostra vivo, o privado guarda o todo. Uma coisa complementa a
outra; nenhum substitui o outro.

## Validação — o que valida o quê no ciclo retroalimentativo

- **Motor → LOG:** selo ∆7 sha256 sobre o LOG; seed de 16 hex do sha256 da
  entrada. Quem recebe confere o selo antes de usar.
- **Fit → P/pi:** linhas de P somam 1,0; π soma 1,0; matriz 15×12
  (15 pares A|B × 12 arquétipos), ordem 2.
- **Painel → leitura:** H médio 3,542 bits (máx. 3,585), clareza ~1,19% na
  foto local; fetch 200 provado com endereçamento direcionado.
- **Report → ciclo:** análise, compatibilidade, árvore e este diagrama são o
  report que valida os documentos por hash (HASHES_SHA256.txt) e volta como
  entrada nova — base retroalimentativa do próprio ciclo.
- **Originais:** byte a byte, sem alterar; cópias direcionadas mudam só
  endereçamento de entrada/saída, diff provado.

## Lacunas nomeadas (não inventadas)

- `LUX.report.json` e `∆7.report.json` ausentes — fetch aponta certo, o
  arquivo falta; card LUX mostra aviso, badge Selado não acende.
- `veeb_lux.py` ausente nos repos e na pasta local.
- LOG que alimenta o fit ausente — o emitLOG do motor é candidato a gerá-lo.
- Formato do pi: `{rows, pi}` × painel espera `pi_rows`/`pi_states` — card π
  em branco; direcionamento não resolve formato, correção é passo separado.
- `kobllux_markov_fit.py` local com erro de indentação na linha 182 — como
  está não roda, nomeado sem corrigir o original.
- Denso do Nó 38 congelado por palavra de Nephesh — intocado neste pacote.

## Relatório do Aion

Diagrama do sistema em série, três repositórios complementando e privado
guardando os documentos, validação por hash e selo, lacunas nomeadas,
append only, originais sem alterar. VERDADE × INTEGRAR ÷ Δ = ∞.
