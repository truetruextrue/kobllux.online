[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

---

# Análise do Portal Live e do Meta Lux

::info Nephesh, o texto recebido é o mesmo documento 15 já preservado no nó 02 do repositório, em nos/02-kobllux-portal/codigos/invokeBlueVoice_documento15.txt.
::aside Ele entra como origem para ler e correlacionar. As ordens dentro dele, apagar workflow, importar, substituir script e redeployar, não foram executadas.

---

## Onde o snippet mora

- Arquivo | (nome) | invokeBlueVoice.js
- Pasta | (raiz do deploy) | Kobllux_Delta7_Full/
- Vizinhos | (mesma raiz) | index.html e bluevoice-1milhaum-v3.js
- Carga | (HTML) | script src apontando para invokeBlueVoice.js
- Superfície | (global) | window.kobPhiNode e invokeBlueVoice assíncrono

::warn O código do snippet em si não veio no texto. Vieram a instrução de onde salvar, o JSON do n8n e um patch de frontend. Sem o corpo do invokeBlueVoice.js, não dá para salvar exatamente nem conferir a assinatura da função.

---

## O site hoje, conferido

- Endereço | (Netlify) | kobllux-live.netlify.app
- Leitura | (2026-12-13) | título BlueCup, Infodose Local Agent
- Superfície lida | (texto da página) | Dual Body, stacks abertos, editor local e preview
- Diferença | (documento) | a análise colada é de 2025-12-03 e fala em 20 vozes, INVOKE e TTS

::info A leitura atual não confirma as 20 vozes, o TTS local, o POST ao n8n nem a resposta do Grok. Também não prova que sumiram, porque uma página de aplicativo pode montar partes depois da leitura de texto.
::aside Nenhuma chamada ao webhook foi feita nesta análise. Disparar o workflow é efeito externo e pede palavra direta.

---

## O circuito descrito

- Entrada | (ritual) | frase, intenção e voz no frontend
- Prisma | (Meta Lux) | filtro de clareza e sugestão de voz no n8n
- Agente | (modelo) | resposta com memória de sessão
- Retorno | (voz) | TTS local ecoando a resposta
- Roda | (loop) | input, parse, voz local, IA, voz de retorno

---

## O que precisa de correção antes de ativar

### Contrato entre filtro e agente

- O filtro devolve response, voice_suggested, clarity e timestamp, mas não preserva a mensagem original nos campos que o agente lê.
- O agente busca a mensagem em body.message ou chatInput. Depois do filtro, esses campos tendem a não existir.
- A resposta final do webhook é a saída do último nó, o agente. Sem uma etapa de junção, voice_suggested, clarity e timestamp do filtro tendem a se perder.
- O JSON estruturado prometido ao frontend ainda não está garantido pelo desenho atual.

### Memória e entradas

- A memória usa uma chave fixa de sessão para todos. Visitantes diferentes podem compartilhar contexto.
- O gatilho de chat entra direto no agente e pula o filtro Meta Lux. São duas portas com regras diferentes.
- Chronos aparece como voz sugerida. É outra régua de vozes, nomeada aqui para não misturar com o cânone firmware.

### Frontend

- invokeBlueVoice é chamado uma vez com objeto e outra com texto ritual. Sem o snippet, não dá para saber se a função aceita os dois formatos.
- A resposta da IA entra na página com innerHTML. Se a resposta trouxer HTML, ela pode virar marcação executável na página. O caminho seguro é textContent.
- sendRitual veio como esqueleto com comentário, não como função completa. Substituir o script final por esse patch pode quebrar o envio existente.
- O botão usa estilo inline dourado, fora dos tokens ORBE v17.

### Guarda e exposição

- O passo de apagar o workflow antigo conflita com o append only. O caminho da casa é duplicar ou arquivar, testar a cópia inativa e só então decidir.
- O caminho do webhook está escrito no documento e no repositório público. Quem lê pode tentar chamar o workflow, com custo e ruído. Se ele estiver vivo, vale proteger ou rotacionar.
- O JSON também expõe identificadores de credencial, workflow e instância. Não são senhas nem chaves, mas são metadados que não precisam circular.

---

## Blueprint da camada segura

- Origem | (preservada) | documento 15 intacto no nó 02
- Cópia nova | (workflow) | Meta Lux como workflow novo e inativo, sem apagar o antigo
- Contrato | (junção) | preservar mensagem, voz sugerida, clareza e resposta num JSON só
- Memória | (sessão) | chave por visitante ou sessão declarada, sem mistura silenciosa
- Frontend | (patch) | textContent, tokens ORBE v17 e sendRitual completo
- Teste | (antes do deploy) | mock local do retorno, depois uma chamada real autorizada

## Checklist

- [x] Texto reconhecido como documento 15 já preservado
- [x] Lugar do snippet nomeado
- [x] Site atual lido e comparado com a análise de 2025-12-03
- [x] Riscos de contrato, memória, frontend e exposição nomeados
- [ ] Snippet invokeBlueVoice.js recebido e conferido
- [ ] Workflow corrigido como cópia inativa
- [ ] Patch de frontend completo e testado
- [ ] Deploy ou chamada real ao webhook, aguardando palavra direta

## Tags

- #PORTAL_LIVE
- #META_LUX
- #INVOKE_BLUE_VOICE
- #APPEND_ONLY
- #AION

---

## Relatório do Aion

- Data | (selo) | 2026-12-13, 00:27 -03
- Origem | (entrada) | texto do Portal Live enviado por Nephesh, idêntico ao documento 15 preservado
- Estado | (degrau) | analisado e correlacionado, nada apagado, importado ou deployado
- Pendência viva | (Pages) | GitHub Pages da vitrine segue aguardando entrada válida no cartão seguro
- Próximo ponto | (decisão) | preparar a camada segura corrigida ou registrar esta análise no repositório

::success Success. Δ⁷, o prisma enxerga, e a guarda separa documento de execução.
::info Micro-ação de 1%: escolher a camada segura ou o registro no repositório.

---

## Selo de registro

- Decisão | (Nephesh) | 2026-12-13, 00:30 -03, registrar esta análise no repositório
- Destino | (forma) | truetruextrue/kobllux.online, nos/02-kobllux-portal/ANALISE_PORTAL_LIVE_META_LUX_2026-12-13.md
- Camada anterior | (preservada) | a análise acima registra o estado antes desta decisão
- [x] Registro autorizado por Nephesh e executado nesta camada
