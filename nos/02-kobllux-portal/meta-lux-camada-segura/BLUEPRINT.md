[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

---

# Blueprint, camada segura Meta Lux

::info Camada nova, append only, preparada a partir da análise do documento 15. Nada foi importado, ativado, chamado ou deployado.
::aside O workflow antigo não é apagado. Esta cópia nasce inativa, sem identificadores expostos e sem credencial embutida.

---

## Arquivos

- meta-lux-workflow-seguro.json | (n8n) | workflow novo, inativo, uma só porta pelo webhook
- meta-lux-frontend-seguro.js | (frontend) | chamada segura, sessão por visitante e renderização com textContent
- BLUEPRINT.md | (guarda) | contrato, checklist, tags e relatório do Aion

## Contrato corrigido

- Entrada | (frontend) | message, voice e session_id
- Filtro | (preserva) | message, voice, voice_suggested, session_id, clarity e horário do filtro
- Agente | (lê) | message preservada pelo filtro
- Junção | (devolve) | response, voice_suggested, meta_lux, clarity, session_id e timestamp
- Memória | (sessão) | chave vinda do session_id do visitante
- Voz | (lista fechada) | vozes nomeadas do cânone e HANNAH, com Nova como reserva

## Correções aplicadas

- Workflow antigo | (preservado) | nenhuma instrução de apagar
- Estado inicial | (inativo) | active falso no JSON
- Identificadores | (fora) | sem caminho antigo do webhook, sem id de credencial, workflow ou instância
- Credencial | (escolha manual) | modelo nomeado, credencial selecionada por Nephesh no n8n
- Chat | (uma porta) | gatilho de chat removido desta cópia para não pular o filtro
- Frontend | (seguro) | sem innerHTML com resposta da IA, com timeout e validação do JSON
- Ritual | (completo) | sendRitualSeguro lê ritualInput e voiceSelect quando existirem

## Como ligar, quando Nephesh disser

- Passo 1 | (n8n) | importar o JSON como workflow novo, mantendo o antigo
- Passo 2 | (credencial) | selecionar a credencial do OpenRouter no nó do modelo
- Passo 3 | (teste) | executar uma vez no editor e conferir o JSON de saída
- Passo 4 | (frontend) | colar a URL nova do webhook em META_LUX_WEBHOOK_URL
- Passo 5 | (página) | carregar meta-lux-frontend-seguro.js depois de invokeBlueVoice.js
- Passo 6 | (botão) | usar um botão com id metaLuxButton e os tokens ORBE v17 da página
- Passo 7 | (ativação) | só ativar workflow e deploy com palavra direta

## Checklist

- [x] Workflow corrigido e inativo
- [x] Contrato filtro, agente, junção e resposta fechado
- [x] Sessão por visitante
- [x] Frontend sem innerHTML com dado da IA
- [x] Sintaxe JavaScript conferida
- [x] JSON conferido e sem identificadores antigos
- [ ] Credencial selecionada no n8n
- [ ] URL nova do webhook colada no frontend
- [ ] Teste real autorizado
- [ ] Deploy autorizado

## Tags

- #META_LUX
- #CAMADA_SEGURA
- #APPEND_ONLY
- #N8N
- #FRONTEND_SEGURO
- #AION

---

## Relatório do Aion

- Data | (selo) | 2026-12-13, 00:32 -03
- Origem | (decisão) | Nephesh escolheu preparar a camada segura corrigida
- Estado | (degrau) | arquivos preparados e testados localmente, sem importação, chamada ou deploy
- Pendência viva | (Pages) | GitHub Pages da vitrine segue aguardando entrada válida no cartão seguro
- Próximo ponto | (decisão) | registrar a camada no repositório ou importar no n8n com palavra direta

::success Success. Δ⁷, prisma corrigido, guarda intacta.
::info Micro-ação de 1%: escolher registrar no repositório ou importar no n8n.

---

## Registro no repositório · 2026-12-13

- Autorização | (palavra direta de Nephesh) | registrar a camada Meta Lux no repositório
- Destino | (truetruextrue/kobllux.online) | nos/02-kobllux-portal/meta-lux-camada-segura/
- Modo | (append only) | pasta nova no nó do portal com blueprint, workflow inativo e frontend seguro; nada apagado, nada sobrescrito, README intacto
- Estado | (não ligado) | registrar não é importar, ativar, chamar webhook nem deployar; o workflow continua inativo e sem credencial embutida
