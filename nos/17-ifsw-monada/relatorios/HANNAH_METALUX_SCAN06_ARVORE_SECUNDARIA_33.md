# ⬡ HANNAH METALUX · SCAN 06 · ÁRVORE SECUNDÁRIA

**Origem imutável:** [commit e12d871](https://github.com/truetruextrue/kobllux.online/commit/e12d871ee54bd6ab0a7036b64f0f05b4f3ad0aa04bafe6affb2fe4545eb2fcd8) · `nos/17-ifsw-monada/index-monada.html`

**GitHub source blob identificado pelo conector:** `ee429278c1961c05dc3c2d53badf8e4aa79bec61526a48b57500c08dc7efb221`.

**Escopo:** auditoria estática, não homologação runtime. Esta publicação é append-only e não modifica o HTML da Mônada. Documentos de referência: relatório Hannah SCAN05 e execução local SCAN06. Data de referência: 2026-12-18 (UTC−03).

## 0x03 · DETECTAR

Foram encontradas **63 referências JS**, **40 referências CSS locais** e **1 documento HTML**, total **104 referências**. O HTML contém **241 IDs únicos** e **3 iframes**; 2 formulários. A presença de uma referência não comprova HTTP 200, execução, nem funcionamento em produção.

## 0x06 · INTEGRAR · 33⅓% conceituais × 3

| Pilar | Peso lógico projetado | Referências | Percentual da contagem |
|---|---:|---:|---:|
| ESTRUTURA | 33,333…% | 78 | 75.00% |
| FLUXO | 33,333…% | 17 | 16.35% |
| VALIDAR | 33,333…% | 9 | 8.65% |

33⅓% × 3 representa **equilíbrio de responsabilidade lógica**, não distribuição igual de quantidade, armazenamento, tempo de CPU, importância de segurança ou falhas. A classificação por nomes é heurística, requer revisão técnica de dependências.

### Unidades verificáveis

- 1 KB = 1.000 B; 1 KiB = 1.024 B.
- 1 MB = 1.000.000 B; 1 MiB = 1.048.576 B.
- HTML anexado do SCAN05: 52.172 bytes = 52,172 KB = 50,949 KiB (medição do anexo). **Não confundir com tamanho do blob do repositório**, que precisa ser medido pelos bytes reais.
- Não foram medidos os bytes dos 103 assets externos nesta execução terminal: a leitura disponível para 17 scripts informa caracteres, não bytes. Marcar esses tamanhos `NOT_MEASURED`; evitar estimar totais em MB sem fonte.

## 0x09 · EXPANDIR · Árvore secundária de referências

### ESTRUTURA — 78 referências

```text
├─ [HTML] index-monada.html
├─ [JS] kard-b/js/37-d49-splash-safe.js
├─ [JS] kard-b/js/38-00-core.js
├─ [JS] kard-b/js/40-02-lifecycle.js
├─ [JS] kard-b/js/41-03-shell.js
├─ [JS] kard-b/js/42-04-tabs.js
├─ [JS] kard-b/js/43-05-window-state.js
├─ [JS] kard-b/js/44-06-resize.js
├─ [JS] kard-b/js/45-07-window-controls.js
├─ [JS] kard-b/js/49-43-book-beauty.js
├─ [JS] kard-b/js/51-document-render.js
├─ [JS] kard-b/js/55-d50-assets.js
├─ [JS] kard-b/js/56-09-bootstrap.js
├─ [JS] kard-b/js/57-10-ubase.js
├─ [JS] kard-b/js/61-14-theme.js
├─ [JS] kard-b/js/62-15-header.js
├─ [JS] kard-b/js/65-40-archetypes-data.js
├─ [JS] kard-b/js/67-42-kob.js
├─ [JS] kard-b/js/68-44-book-actions.js
├─ [JS] kard-b/js/70-46-di-icon.js
├─ [JS] kard-b/js/72-47-cob-theme-sync.js
├─ [JS] kard-b/js/73-48-cobos.js
├─ [JS] kard-b/js/74-patch-31.js
├─ [JS] kard-b/js/75-patch-32.js
├─ [JS] kard-b/js/76-fleet.js
├─ [JS] kard-b/js/77-universe41.js
├─ [JS] kard-b/js/78-book-actions41.js
├─ [JS] kard-b/js/81-d45-controls.js
├─ [JS] kard-b/js/82-d47-gallery.js
├─ [JS] kard-b/js/83-d50-orb.js
├─ [JS] kard-b/js/84-d55-view-actions.js
├─ [JS] kard-b/js/85-d58-rollout.js
├─ [JS] kard-b/js/86-d59-symbol.js
├─ [JS] kard-b/js/87-d59-main.js
├─ [JS] kard-b/js/88-d61-idle.js
├─ [JS] kard-b/js/92-d71-intro.js
├─ [JS] kard-b/js/94-d72-kob-symbol-adapter.js
├─ [JS] kard-b/js/95-bloco-95.js
├─ [JS] kard-b/js/96-bloco-96.js
├─ [JS] kard-b/js/97-bloco-97.js
├─ [JS] kard-b/js/98-kard-header-active-arch.js
├─ [JS] kard-b/js/99-kblx-ponte-ligada.js
├─ [CSS] kard-b/css/01-ifsw-01.css
├─ [CSS] kard-b/css/02-ifsw-02.css
├─ [CSS] kard-b/css/03-ifsw-03.css
├─ [CSS] kard-b/css/04-delta41.css
├─ [CSS] kard-b/css/05-d45-session-controls.css
├─ [CSS] kard-b/css/06-d46-day-override.css
├─ [CSS] kard-b/css/07-d47-gallery-pill.css
├─ [CSS] kard-b/css/08-d47-override.css
├─ [CSS] kard-b/css/09-d48-override.css
├─ [CSS] kard-b/css/10-d49-final-override.css
├─ [CSS] kard-b/css/11-d51-override.css
├─ [CSS] kard-b/css/12-d52-override.css
├─ [CSS] kard-b/css/13-d53-override.css
├─ [CSS] kard-b/css/14-d54-override.css
├─ [CSS] kard-b/css/15-d55-header.css
├─ [CSS] kard-b/css/16-d56-actions.css
├─ [CSS] kard-b/css/17-d56-import.css
├─ [CSS] kard-b/css/18-d57-gallery.css
├─ [CSS] kard-b/css/19-d58-rollout.css
├─ [CSS] kard-b/css/20-d59-layout.css
├─ [CSS] kard-b/css/21-d61-idle-fleet.css
├─ [CSS] kard-b/css/22-d62-layout.css
├─ [CSS] kard-b/css/23-d63-layout.css
├─ [CSS] kard-b/css/24-d64-layout.css
├─ [CSS] kard-b/css/25-d68-header.css
├─ [CSS] kard-b/css/26-bloco-26.css
├─ [CSS] kard-b/css/27-bloco-27.css
├─ [CSS] kard-b/css/28-kard-v31-style.css
├─ [CSS] kard-b/css/32-nanai-fixed-header.css
├─ [CSS] kard-b/css/33-kard-b-header-feedback.css
├─ [CSS] kard-b/css/34-kard-b-dock-polish.css
├─ [CSS] kard-b/css/35-bloco-35.css
├─ [CSS] kard-b/css/36-kard-main-layer.css
├─ [CSS] kard-b/css/93-d72-kob-original-skin.css
├─ [CSS] kard-b/css/99-d72-kard-final-polish.css
├─ [CSS] kard-b/css/100-d72-kard-light-contrast.css
```

### FLUXO — 17 referências

```text
├─ [JS] kard-b/js/39-01-audio.js
├─ [JS] kard-b/js/48-37-tts-blocks.js
├─ [JS] kard-b/js/52-17-frame-bridge.js
├─ [JS] kard-b/payloads/53-g39-payloads.json.load.js
├─ [JS] kard-b/payloads/54-d50-source-assets.json.load.js
├─ [JS] kard-b/js/58-nebula41.js
├─ [JS] kard-b/js/59-12-tts.js
├─ [JS] kard-b/js/60-13-sfx.js
├─ [JS] kard-b/js/63-38-tts-chunker.js
├─ [JS] kard-b/js/64-39-kob-bus.js
├─ [JS] kard-b/js/66-41-arch-loader-bridge.js
├─ [JS] kard-b/js/69-45-profile-voice.js
├─ [JS] kard-b/js/71-70-transition-melody.js
├─ [JS] kard-b/js/80-home-bridge.js
├─ [JS] kard-b/payloads/89-d65-tone-inline.js.txt.load.js
├─ [JS] kard-b/js/91-d65-sonoro.js
├─ [CSS] kard-b/css/90-d65-sonoro-style.css
```

### VALIDAR — 9 referências

```text
├─ [JS] vendor/supabase.js
├─ [JS] config.js
├─ [JS] kard-b/js/46-08-persistence.js
├─ [JS] kard-b/js/47-16-document-vault.js
├─ [JS] kard-b/js/50-tts-guard.js
├─ [JS] kard-b/js/79-injector.js
├─ [CSS] kard-b/css/29-authorize-crystal-refinement.css
├─ [CSS] kard-b/css/30-authorize-identity-gate.css
├─ [CSS] kard-b/css/31-kard-auth-collapse.css
```

## 0x07 · SELAR · Estado

- `PASS`: inventário do HTML-fonte e classificação de referências.
- `PASS`: testes locais de consistência do relatório/JSON no pacote externo (6 asserções).
- `BLOCKED`: runtime do site publicado — sem evidência suficiente para homologar.
- `NOT_RUN`: Android/Redmi físico; interações reais de login, Vault, som, TTS, SFX, iframes, navegação e persistência.

**Princípio Hannah:** não inferir aprovação a partir de código estático nem de viewport emulada. Evidências futuras devem incluir ID do teste, ação, esperado, resultado, screenshot/log sanitizado, ambiente e hash.

**Lei simbólica:** VERDADE × INTEGRAR ÷ Δ = ∞. **Produto aritmético:** 3 × 6 × 9 × 7 = 1134.
