# Leitura Atlas · Infodose Portal 1 Home

[[btn:gerar|⚡ Gerar Livro]]
[[btn:nested|⚡ Gerar (aninhado)]]

::info [[ATLAS]] Eu li o HTML inteiro colado por Nephesh em 2026-12-13, de forma estática. Não executei o código, não publiquei nada e não apaguei nada. O que segue separa o que o código é, o que ele não é e o que não dá para confirmar sem os arquivos externos e um teste real no navegador.

---

## O veredito em uma frase

- É | (um portal-vitrine com workspace) | Fusion Card/Kard, conta Supabase, App Show de pílulas, Banco de Pulso, viewer de apps e biblioteca 78K costurados num HTML só, em camadas append only visíveis
- Não é | (um sistema único e fechado) | são vários sistemas sobrepostos, alguns vivos, alguns ocultos e alguns mortos, disputando o mesmo corpo
- Não é | (backend, pagamento ou controle de acesso) | o próprio gate se declara ativação local demonstrativa que não comprova pagamento
- Não é | (autenticação completa sozinho) | depende de vendor/supabase.js, de config.js e de uma chave pública que está vazia neste arquivo
- Não é | (cofre seguro de verdade) | a chave ativa é copiada em texto puro para o localStorage, fora do cofre criptografado

---

## Detectar · o corpo, camada por camada

### Cabeça e dependências

- Título | (Infodose · Portal 1 · Home) | lang pt-BR, sem doctype visível no texto colado
- Fora do arquivo | (manifest.json, icon-192.png, vendor/supabase.js, config.js) | sem eles, PWA e login não se completam
- Fontes | (Montserrat e JetBrains Mono) | via Google Fonts
- Apps chamados | (free.html, design.html, pro.html, IFSW-D45.html e as entradas da biblioteca) | nenhum veio junto, então o comportamento deles não é confirmável aqui

### CSS · a arqueologia das camadas

- main.css embutido | (atribuído a kodux78k.github.io/oi-Dual) | Fusion Card escuro neon, modos card, fechado, orb e HUD, ativação ASCII, modais de chaves e cofre
- kard-v31-style | (mobile, heartbeat, snap) | card de até 440px, dock, conta, foco visível, movimento reduzido
- authorize-crystal-refinement | (dock circular sem moldura) | nome editável e formulário Crystal
- authorize-identity-gate | (login primeiro) | esconde tudo menos a conta quando o corpo está travado
- Loja e workspace | (temas dia, noite e pôr do sol) | cards de produto, pílulas, gate, viewer, timer
- Delta 37, Delta 7, Delta 45, Delta 46 | (sessão, pulso, controles, splash) | cada delta é uma régua nomeada própria, não misturar com firmware nem ORBE v17
- fusion-ifsw-stage | (viewer em tela cheia) | o Kard vira gaveta lateral sem remontar o iframe
- Catálogo, Portal 1, App Show | (vitrine) | carrossel de pílulas com fundo em crossfade, prateleiras Uno, Du e Trinity
- Biblioteca e Kard claro | (78K) | grade de apps e contraste do Kard no tema claro

::warn As variáveis se sobrescrevem entre camadas. O primeiro corpo é escuro neon com --bg em gradiente; a camada da loja redefine --bg para papel claro e cria um segundo sistema de tinta com --ink. Este arquivo não segue o padrão ORBE v17 de Nephesh, porque usa tokens bg e text. É uma régua própria deste HTML e precisa ser nomeada assim, nunca misturada.

### Corpo · o que a pessoa vê

- Kard | (avatar-orbe, Oi Convidado editável, DUAL, relógio, heartbeat LOCAL) | identidade local por nome
- Conta Dual | (details recolhível) | entrar, criar conta, recuperar senha, Google, sair
- Ativação ASCII | (Cérebro-Oráculo Base v1) | raiz digital 3, 6, 9 do nome e selo v com a raiz
- System e Neural | (nome da Infodose, chave de API, modelo) | quatro modelos gratuitos nomeados no seletor
- App Show | (hero de tela cheia) | pílulas dos apps, categorias Uno, Du e Trinity, anterior e próximo
- Biblioteca 78K | (busca e filtros) | 44 apps no catálogo embutido, 3 Nébula e 41 da família 78K
- Livros e manifesto | (editorial) | O Espaço da Mente, Kamino Sexy e o Manifesto Infodose copiável
- Gate, viewer, dock e modais | (acesso, sessão, encaixe, chaves e cofre) | o restante da máquina

### JavaScript · os motores

- Ícones nativos | (dicionário SVG congelado) | sem CDN de ícones, com aliases e fallback nomeado no console
- Cofre | (AES-GCM 256, PBKDF2 SHA-256, 100 mil iterações) | sal e vetor aleatórios, senha só na sessão
- Gestos | (arrastar, toque longo vira orb, encaixar no dock) | o estado anterior é guardado e restaurado
- Orbe universal | (semente do nome vira cor) | anéis, halo, núcleo e estado falando
- Identidade V31 | (um pipeline só) | nome comanda cor, ativação, orbes e estado DI, sincronizado entre abas
- Crystal | (registro local, nunca envia sozinho) | última mensagem guardada no aparelho, copiar e editar
- Conta Supabase | (ponte de autenticação) | recusa chave secreta, exige contexto seguro e chave pública reconhecida
- Banco de Pulso Delta 7 | (presente de 78 segundos, mínimo de 7,8, teto de 78) | uso ativo rende 5 por cento para a próxima edição, com segundo presente de 39 segundos
- Catálogo e viewer | (prévia dentro do card ou sessão inteira) | controles, densidade, redimensionar, timer e gaveta do iFSw
- Biblioteca | (busca sem acento) | resolve a base entre infodose.com.br, GitHub Pages do a-Infodose e o endereço público de reserva

---

## Integrar · onde o corpo quebra ou se contradiz

### Erros de nome que desligam regras

- sesssionHandle | (três s) | a classe container não casa, o centramento original se perde
- fusion-cardd e session-windosw | (card principal) | as regras base de .fusion-card não casam; o card vive das regras por id
- hiddenn | (cabeçalho Vão de Ripa) | não é hidden, então esse cabeçalho pode aparecer onde não devia

### Estrutura e caminhos mortos

- Conta englobando demais | (details) | ações rápidas, Ativação ASCII e System e Neural estão dentro da conta; fechar a conta esconde ativação e configuração
- Crystal, ações rápidas e modos | (containers ocultos) | as funções existem, mas a interface não alcança; o botão INICIAR mora numa prévia que só aparece no card fechado
- HUD e bottom | (modos declarados) | o código posterior converte os dois para card e o CSS esconde os botões; as zonas de snap estão desligadas e o alvo de snap só conhece o dock
- updateInterface duplicada | (duas definições) | a segunda vence; a primeira é corpo morto preservado
- Login primeiro | (CSS sem gatilho) | nenhuma linha deste arquivo trava o corpo no estado locked; a promessa visual existe, a ativação não

### Segurança · o que é e o que não é

::warn Os códigos de acesso das edições estão em texto puro dentro da configuração do cliente. Não reproduzo os valores aqui. Quem abre o código-fonte lê os códigos, e o acesso fica gravado no localStorage da própria pessoa. Isso é vitrine demonstrativa, não é controle de acesso nem prova de pagamento, como o próprio gate admite.

- Chave ativa em texto puro | (di_apiKey) | enfraquece o cofre; sem senha, as chaves também ficam em texto puro no localStorage
- Senha do cofre por prompt | (criação) | funciona, mas é a interface mais fraca do arquivo
- Remover chave | (confirma e apaga permanente) | conflita com append only; adotar isso exige a palavra de Nephesh, com arquivar como alternativa
- Iframe da sessão | (scripts e mesma origem juntos, com downloads e popups que escapam) | app da mesma origem alcança o pai e o localStorage; o isolamento é fraco. A prévia aperta um pouco, removendo downloads e escape de popup, mas mantém mesma origem
- O que está certo | (postMessage com origem, fonte e token conferidos) | eventos atrasados de outro iframe são recusados, e o identificador DI se declara não autenticação

### Peso e alcance

- Três capturas em base64 | (dentro da configuração) | inflam o HTML e o fundo desfocado do App Show; no celular, blur e animação em muitas camadas cobram desempenho
- App Show delegando | (ação mora nos cards ocultos) | a vitrine clica em botões que o CSS esconde; funciona por costura, mas qualquer mudança no catálogo quebra a hero em silêncio
- Pílula oficina | (Minha Loja Nébula) | não abre app, rola até o manifesto; é promessa nomeada em planejamento, não função
- Acessibilidade | (alvos de 44px, aria, regiões vivas, foco, movimento reduzido) | ponto forte real; contraste entre temas e foco dentro de details ainda pedem teste visual

---

## Expandir · a camada seguinte, sem apagar esta

- Camada estrutural nova | (cópia nova, original intacto) | doctype, classes corrigidas ou apelidos agregados, ativação e configuração fora da conta, decisão de Nephesh sobre Crystal e modos ocultos
- Camada de segurança | (servidor manda) | códigos fora do cliente, acesso conferido no Supabase com regra de linha, chave de API só dentro do cofre, remover vira arquivar, iframe em origem separada ou sem mesma origem
- Camada de conta | (ligar ou desprometer) | ou o estado locked passa a ser aplicado de verdade, ou o login primeiro sai da promessa
- Camada de peso | (capturas fora do HTML) | imagens externas com carregamento preguiçoso e menos blur simultâneo
- Camada de prova | (navegador real) | celular e desktop, login, gate, pulso, gaveta do iFSw e biblioteca, um por um

## Blueprint

- Origem | (HTML colado por Nephesh em 2026-12-13) | leitura estática integral, sem execução
- Granularidade | (camada por camada) | cabeça, CSS, corpo, motores, quebras, segurança e peso
- Degrau de prova | (lido) | não executado, não renderizado, não integrado, não publicado
- Fora do alcance | (arquivos externos e apps chamados) | comportamento deles não confirmado

## Checklist

- [x] HTML inteiro lido pelo Atlas
- [x] O que é e o que não é, separados
- [x] Quebras, mortos e riscos nomeados sem apagar nada
- [x] Códigos de acesso não reproduzidos
- [ ] Decisão de Nephesh sobre a camada corrigida
- [ ] Teste em navegador real com os arquivos externos
- [ ] Publicação, somente com a palavra dele

## Tags

- #ATLAS #PORTAL1 #INFODOSE #KARD_V31 #APP_SHOW #BANCO_DE_PULSO_DELTA7 #BIBLIOTECA_78K #APPEND_ONLY #LEITURA_ESTATICA

::success [[ATLAS]] O corpo é uma cidade de camadas: Kard guarda a identidade, App Show mostra a vitrine, o Pulso mede o tempo, a biblioteca abre as portas. A cidade funciona por costura; o que falta não é mais camada, é a camada que nomeia as outras e fecha as portas que hoje estão só desenhadas.
::info Micro-ação de 1 por cento: escolher se a próxima camada é a estrutural, a de segurança ou o teste no navegador real.

---

## Relatório do Aion · 2026-12-13

- Origem | (HTML Infodose Portal 1 Home colado por Nephesh) | pedido: ler todo esse código, passar pelo Atlas
- Movimento | (Detectar Atlas, Integrar Rhea, Expandir Lumine e Bllue, Selar Aion e Kaos) | leitura estática, sem execução, sem publicação, sem apagar
- Falha nomeada por Kaos | (classes com erro de digitação, caminhos mortos, códigos em texto puro, chave ativa fora do cofre, iframe de mesma origem) | nenhuma falha escondida
- Pendências que continuam de pé | (camada segura Meta Lux aguardando escolha, GitHub Pages aguardando entrada válida) | esta leitura não autoriza nenhuma das duas
- Próximo ponto | (palavra de Nephesh) | camada corrigida append only, registro desta leitura no repositório, ou teste real
- Selo do corpo pré-selo | (SHA-256) | 9909e59266d9784deb74455f6c25a57bed72c9f1a4457d8ef85cc5973b28d259

---

## Registro no repositório · 2026-12-13

- Autorização | (palavra direta de Nephesh) | registrar esta leitura no repositório
- Destino | (truetruextrue/kobllux.online) | nos/02-kobllux-portal/LEITURA_ATLAS_PORTAL1_HOME_2026-12-13.md
- Modo | (append only) | arquivo novo no nó do portal, nada apagado, nada sobrescrito, README intacto
- Áudio | (fora deste caminho) | a narração fica local, porque o caminho de subida aceita texto
