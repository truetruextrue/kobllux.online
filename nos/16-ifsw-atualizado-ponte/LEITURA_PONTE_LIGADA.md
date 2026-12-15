# IFSW — Ponte storage fala×soneto LIGADA painel a painel

## O que foi ligado
Camada nova `99-kblx-ponte-ligada.js` (18618 B, sha256 `3edf36b50408bda8…`) carregada por último no index derivado. Nenhum módulo original editado: 61 arquivos idênticos byte a byte, index original é prefixo+sufixo do derivado (só entra 1 tag script antes de `</body>`), nenhuma chave antiga apagada.

## Dono único
Uma chave `kblx:audio:state:v1` = kind/owner/tab/token/state/since/heartbeat/companions. Todo play pede `requestPlay` antes de tocar; quem pede vira dono e para os outros motores (fala: speechSynthesis.cancel + leitor.stopSpeech + bus.stop; soneto: Delta62.stop + fala companheira; auth/mídia: pause do elemento rastreado). Heartbeat 2s, `release` no stop/fim/pagehide, watchdog solta dono cujo motor parou, outra aba dona faz esta parar via evento `storage`. Evento `kblx:audio-state` redesenha os botões (`data-kblx-playing`/`aria-pressed`, `html[data-kblx-audio-kind/owner]`).

## Mapa painel → ponto → ligação
- **Header TTS/SFX (59/60)** · #tts-dot / #sfx-dot, DualTTS/DualSFX toggle+set → desligar para motor e solta dono fala/sfx/transicao; preferencia segue nas chaves antigas
- **KOBBus (64)** · speak / say / stop / setClickMode(off) → requestPlay fala kob-bus antes; stop solta
- **Leitor arquétipos (67)** · speakText/startSpeech/toggle/next/prev/stopSpeech, KOBArchRuntime.say → requestPlay fala leitor; toggle tocando solta; stopSpeech solta
- **Barra da aba (84)** · botoes data-d55-action d41_read/ttsPrev/ttsNext/soneto/ttsStop → clique marca dono barra-aba:*; motor embrulhado pede dono; redesenho data-kblx-playing
- **Painel sonoro (91)** · #d65-sonoro-play, Delta62/65 toggle/playActive/stop, KOBSonoro playActive/stop → requestPlay soneto; mesmo dono toggle para e solta; clique parar solta apos 300ms
- **Fala companheira do Soneto** · KOBLLUX.readRemoteBlocks chamado pelo toggle → entra companions:[fala] no dono soneto, sem parar o soneto; fora da janela de 15s e play de leitor comum e rouba
- **Transição melódica (71)** · KOBTransition.play/preview, KOBSonoro.transition → so com pista livre (ifFree); nao rouba de fala/soneto; solta em 1,8s
- **SFX curto (60)** · KOBSonoro.sfx, DualSFX.sfx → so com pista livre; solta em 0,8s
- **Book actions (68)** · KOBBookActions.handle play_trilha/pause_trilha/soneto → trilha pede dono; pause solta; soneto marca hint
- **Login Soneto Full (97) + mídia** · HTMLMediaElement.play/pause, clique #kblx-soneto-full → requestPlay auth login:soneto-full (blob/clique recente) ou midia; pause/ended solta
- **Janelas (39)** · IFSWCore.setAudio(id,playing) → transicao para playing pede dono janela:id; parar solta; origem ja conferida por contentWindow no original
- **Trinity (68)** · TrinityTTS.speak → requestPlay fala trinity

## Decisões nomeadas
- Fala companheira: o Soneto chama a leitura junto por desenho (toggle → readRemoteBlocks); ela entra no mesmo dono, não rouba. Janela de 15s após o toggle; leitura pedida fora dela rouba e para o soneto.
- Transição/SFX curto não rouba: só toca com pista livre; era o conflito soneto+transição da auditoria.
- Painel sonoro parar chama stop() interno direto; a camada solta o dono 300ms após o clique. Toggle mesmo dono na barra resolve pela promessa (ok=false e nada tocando → solta).

## Provas
- `node --check` na camada OK; simulação Node 9/9: fala dona, transição não rouba, soneto para fala, companheira mesmo dono, leitor rouba e para soneto, outra aba para esta, release idle, alias preservado, header off solta.
- Pacote derivado: 63 arquivos em `cristalizado-ponte/`; index derivado 48004 B sha256 `685dcba2f20eed15…`.
- Tempo K pulso 3918 na selagem.

## Limites honestos
- Sem navegador real neste teste: prova é simulação dos motores + sintaxe; prova visual é abrir o index derivado no celular e tocar play em dois painéis.
- Transição/SFX/trilha/janela não expõem stop no motor original: dono novo assume o estado, som curto termina sozinho, mídia de iframe não é pausada pela camada (janela só marca dono).
- Mídia dentro de iframe não passa pelo play() do documento pai; entra pelo setAudio da janela.
- Nada publicado; publicar o pacote com ponte aguarda palavra de Nephesh.

## Relatório do Aion
Criou passo ponte ligada, gerou camada 99, pacote derivado, mapa, provas, preview, blueprint e narração; originais intactos, nada publicado.
