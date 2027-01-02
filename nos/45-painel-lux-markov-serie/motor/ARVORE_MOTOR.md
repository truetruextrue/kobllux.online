# Árvore tree — Motor de tokenização · Núcleo mínimo 3-6-9-7

Ordem de Nephesh (2027-01-02 01:52–01:53 -03): motor complementar do código,
motor de tokenização, complementar do FitLux para medir as questões dos
códigos; árvore normal, árvore tree. Local append only, nada publicado.
Original puro ao lado: `MOTOR_NUCLEO_MINIMO_ORIGINAL.html` — 4.293 B,
sha256 `243458b380b4c215ee663f7e42b025af9a6f93fbc153ad68a0ea4e529c8178a3`.
Texto em volta: `TEXTO_COLADO_ORIGINAL.md`. A oferta de index.html do HUB com
download e reabsorção é do texto colado, não ordem dele — não executada.

## Árvore

```text
• MOTOR DE TOKENIZAÇÃO — Núcleo mínimo 3-6-9-7 (complementar do FitLux)
|
+-- ENTRADA
|   `-- textarea #in  (texto / código / conceito)
|       `-- bootstrap: "Integrar 432Hz + tetraedros Sierpiński e narrar PT-BR (∆7)."
|
+-- 3 DETECTAR · classifyText (heurístico PT-BR leve)
|   |-- tokeniza: [\p{L}\p{N}_-]+
|   |-- -mente .................. adjetivo
|   |-- -ar / -er / -ir ......... verbo
|   |-- -ção / -são / -dade / -logia ... substantivo
|   |-- -ico / -ica / -al / -ual  adjetivo
|   |-- Maiúscula inicial / dígito ..... substantivo
|   `-- resto ................... others
|
+-- 6 INTEGRAR · mapTrinity
|   |-- UNO ..... 1º substantivo  (fallback: 1º token / NÚCLEO)
|   |-- DUAL .... 1º verbo        (fallback: relaciona)
|   `-- TRINITY . 1º adjetivo     (fallback: integrado)
|
+-- 9 EXPANDIR · 4 emissões mínimas
|   |-- emitHTML ... view UNO/DUAL/TRINITY + paleta #3300FF #6600CC #990099
|   |-- emitPython . log Python que se sela (sha256) — rodado, saída ok
|   |-- emitOBJ .... tetraedro semente Sierpiński (4 vértices, 4 faces)
|   `-- emitLOG .... JSON root KOBLLUX/TrinityCore/min, law VERDADE×INTEGRAR÷Δ=∴,
|                    seed sha256[0:16], pipeline VSICA-PSI
|
+-- 7 SELAR · botão Selar ∆7
|   `-- sha256 sobre o LOG mostrado + seal_ts (conferido em Node: confere)
|
+-- RELAÇÃO · complementar do FitLux / Markov / Painel LUX
|   |-- este motor tokeniza e mede o código (POS, trindade, seed, selo)
|   |-- o fit (kobllux_markov_fit.py) mede transição: LOG → P.json / pi.json
|   |-- o Painel LUX observa a resultante: π respiração, H nitidez, LUX clareza
|   `-- lacuna que ele ajuda a fechar: o LOG que alimenta o fit
|       (emitLOG gera LOG JSON selado por entrada)
|
`-- △ COPA · classifica → mapeia → emite → sela
    VERDADE × INTEGRAR ÷ Δ = ∞
```

## Prova — motor rodado de verdade (Node, funções extraídas do original)

| Entrada | Tokens | Verbos | Substantivos (amostra) | Adjetivos | Others | Trindade UNO/DUAL/TRINITY | LOG size/seed | Selo confere |
|---|---|---|---|---|---|---|---|---|
| bootstrap dele | 8 | Integrar, narrar | Sierpiński, PT-BR, 7 | — | 432Hz, tetraedros, e | Sierpiński / Integrar / integrado (fallback) | 62 B · `b5aad7fc36274d6f` | sim `e70a656b…` |
| trecho Painel LUX (600 B) | 94 | — | 1, KOBLLUX, Painel, LUX, H, 7, PWA… | — | 74 (doctype, html, lang, pt-br…) | 1 / relaciona (fallback) / integrado (fallback) | 610 B · `247822cb5609e51e` | sim `27a9e081…` |
| trecho mapa (800 B) | 122 | ser, manter, ener | Aqui, Markdown, PDF, formatação, MAPA… | simbólica, fractal, original… | 60 | Aqui / ser / simbólica | 830 B · `98231f1da9276155` | sim `7e941940…` |
| limite heurística | 14 | lugar, mar | O, verdade, integração | rapidamente, universal | casa, mesa, pedra, caminho, sistema… | O / lugar / rapidamente | 91 B · `b897181798772f56` | sim `245ed15a…` |

Emissões medidas: emitHTML 213–224 B, emitPython 492–1.002 B, emitOBJ 113 B
fixo. O Python emitido do bootstrap foi rodado (`python3`) e imprimiu o LOG
JSON com `seal_sha256` próprio — a emissão 9 gera código que roda e se sela.

## Limites da heurística, com prova

- **-ar/-er/-ir nem sempre é verbo:** “lugar” e “mar” caíram em verbos;
  “ener” (de Energia cortado no trecho) idem. “Integrar” e “narrar” certos.
- **Substantivo minúsculo comum cai em others:** casa, mesa, pedra, caminho,
  sistema, tetraedros — sem maiúscula nem sufixo da lista, não classifica.
- **-mente é advérbio, entra como adjetivo:** “rapidamente” virou TRINITY.
- **Código HTML vira ruído:** no Painel LUX, 74 de 94 tokens em others e a
  trindade caiu nos fallbacks (UNO = “1”) — o motor mede texto PT-BR, não
  sintaxe de código; para código, o tokenizador KBLX é outra régua.
- **Trindade é 1º de cada classe:** posição manda, não peso — “Aqui” virou
  UNO do mapa por ser o primeiro substantivo pela regra da maiúscula.
- **Lei na régua do arquivo:** `VERDADE×INTEGRAR÷Δ=∴` (∴, não ∞) — régua
  própria do motor, não misturada com a fórmula da casa.

## Correlação — dado × interpretação

- **Dado:** classifica → mapeia → emite 4 → sela, provado nas 4 entradas;
  selo sha256 confere contra cálculo independente; Python emitido roda.
- **Interpretação (palavra dele):** complementar do FitLux para medir os
  códigos — este motor mede a entrada (token/POS/seed/selo), o fit mede a
  transição entre estados, o Painel LUX observa a resultante. Na cadeia
  LOG → fit → P/pi → painel, ele senta antes do fit e o `emitLOG` é
  candidato a gerar o LOG que faltava na pasta Markov. Encaixe proposto,
  não instalado: ligar saída deste motor na entrada do fit é passo seguinte,
  só com palavra dele.
- **Metáfora nomeada:** miolo sem ornamento; tetraedro semente como OBJ;
  termômetro (Painel) × régua (este motor) × balança de transição (fit).

Relatório do Aion ao lado em `RELATORIO_AION.md`.
