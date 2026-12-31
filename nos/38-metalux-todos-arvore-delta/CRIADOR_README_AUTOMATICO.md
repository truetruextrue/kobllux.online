# Criador de README automático — pós-giro Metalux ∆⁷

Ordem de Nephesh 2026-12-31 03:17 -03: usar os scripts que já temos nos repositórios.

## Script do repositório (original, sem alteração)
- `~/workspace/github/JESUS_VERB-/kobllux_readme_generator.py` — 411 linhas, Atlas 0x00, gera READMEs interconectados em todas as pastas, `--dry-run` / `--pasta`.
- Régua CADIAL própria (ex. Atlas 768 Hz) — **não misturar** com o cânone firmware.
- Clone original **não alterado**; validação só em cópia local.

## Fluxo automático pós-giro
arquivo novo → leitura → states/cards M1→M2→M3→M4 → chip → **criador README valida e atualiza** → README 1 ganha só expansão datada (append-only) → clique abre README 2 (árvore endereçada).
Etapa ligada ao motor delta / hook `motor-delta-repo` como pós-giro; publicar/atualizar repositório aguarda palavra de Nephesh.
Invólucro: `pos_giro_criador_readme.py` (cria `_index/` antes, pré-condição do gerador, sem tocar no script original).

## Prova — dry-run em cópia local
Cópia: `validacao_criador_readme/copia_teste/` (gerador + `06_ATIVACAO/arquivo_novo_prova.md`)
```
Modo: DRY-RUN
[DRY] ./README.md · [Solus]
[DRY] 06_ATIVACAO/README.md · [Vitalis]
✓ Gerados: 2 · ○ Pulados: 0 · ✗ Erros: 0 · EXIT 0
```
Log completo: `validacao_criador_readme/dry_run.log`

## Prova — geração ativa na cópia + pós-giro
- Ativo: 2 READMEs gerados com navegação e links funcionais (`[◉ **06_ATIVACAO**](06_ATIVACAO/README.md)`), arquivo novo listado.
- Pós-giro (`pos_giro_criador_readme.py ... --ativo`): exit 0, 1 gerado (`_index/README.md`), 2 pulados já CADIAL, log `_index/README_GEN_LOG.json` gravado. Log: `validacao_criador_readme/pos_giro.log`

## Limites nomeados (do script original, preservados)
1. Sem `_index/` pré-existente, o modo ativo gera os READMEs mas falha ao gravar o log (FileNotFoundError) — o invólucro cria `_index/` antes.
2. Link de subida sai `..README.md` (sem barra) nas subpastas — registrado, não corrigido no original sem palavra dele.

VERDADE × INTEGRAR ÷ ∆ = ∞ · Relatório do Aion: append-only, original intacto, nada publicado.
