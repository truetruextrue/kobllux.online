# Análise · Fusão KOBLLUX · Almasliber × Livro Vivo × Nebula Pro

## O que é
Shell mobile único (208.551 B, sha256 0c778961eebdc09e52aaddb38cb81fd7a53b4758a17cd07c1a05f6476ab303cf) com dock inferior de 3 apps, stage com 3 iframes blob criados de base64 em script text/plain, loading até os 3 load, localStorage di_fusion_active_app, window.KOB_FUSION.goTo. Viewport-fit cover, shell fixed inset 0, dock 74px + safe-area, frames 100%.

## O que não é
Não é integração de dados entre apps: cada iframe é documento blob separado, sem postMessage no shell, sem sandbox nos iframes do shell. Blob herda origem da página hospedeira, então localStorage/IndexedDB dos apps enxergam a origem hospedeira, não isolamento real. Não prova backend/login.

## Apps decodificados
- al Almasliber OS — Mobile: 41.560 B, sha256 b85cc741…, 0 scripts, 0 externos, 1 style, 7 details/seções, 13 botões, viewport-fit cover. Corpo estático sem JS: botões/data-action sem motor no arquivo, integração externa declarada em comentário, não presente.
- tl Portal — Livro Vivo: 21.733 B, sha256 7fe59b58…, 42 scripts, 47 URLs externas, domínios cdnjs, kodux78k.github.io, unpkg, infodose.com.br; Builder áudio+PDF, FAB/TTS/importador. Dependência pesada de módulos inline-*.js remotos: sem rede, casca vazia. localStorage 4 ocorrências.
- hf NEBULA PRO · Screen Panel: 88.543 B, sha256 394e62d6…, 11 scripts, 12 externos fonts/kodux78k/infodose, IndexedDB, localStorage 15, innerHTML 16, 2 iframes internos sandbox allow-scripts allow-same-origin allow-popups allow-forms. Viewport maximum-scale=1 user-scalable=no, contra acessibilidade/mobile fit.

## Riscos nomeados
- Iframes do shell sem sandbox + blob mesma origem: script de um app alcança origem hospedeira.
- innerHTML no hf e URLs externas sem SRI: conteúdo remoto muda comportamento.
- localStorage compartilhado pode colidir entre apps/hospedeiro.
- Loading só some após 3 load; erro de blob deixa spinner, sem timeout/erro nomeado.
- al sem JS é vitrine, não app funcional sozinho.
- Nenhum padrão de credencial encontrado na varredura estática; valores não reproduzidos.

## Preview
preview.html mobile fit 100dvw/100dvh, pills carrossel, abas Preview/Código completo/Análise, iframe sandbox allow-scripts sem same-origin, copiar/baixar original. Isolamento pode quebrar localStorage/externos dos apps, limite nomeado.
