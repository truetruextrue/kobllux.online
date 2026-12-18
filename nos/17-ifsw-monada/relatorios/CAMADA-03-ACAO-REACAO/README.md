# ⬡ HANNAH METALUX · CAMADA 03 · AÇÃO, REAÇÃO E RESTAURAÇÃO

::info Adendo à [Camada 02](../CAMADA-02-DISTINCAO/README.md). Ensaio local com o módulo original de persistência. Nenhuma mudança na aplicação ou no storage real. ::

## 0x03 · DETECTAR · O ponto

Uma janela de teste com duas abas, largura 600 px e um HTML sintético sem scripts. Identidade, conteúdo, aparência e estado são observados separadamente. O [módulo de persistência](https://github.com/truetruextrue/kobllux.online/blob/e1c0f6987744421136063190dc1480fb25fc6be7b9de569a383d55f2e517640a/nos/17-ifsw-monada/kard-b/js/46-08-persistence.js#L18-L93) serializa a janela; o [módulo de abas](https://github.com/truetruextrue/kobllux.online/blob/e1c0f6987744421136063190dc1480fb25fc6be7b9de569a383d55f2e517640a/nos/17-ifsw-monada/kard-b/js/42-04-tabs.js#L100-L130) resolve a aba pelo ID e chama a montagem.

## 0x06 · INTEGRAR · A linha

Entrada sintética → serializar → gravar → reler → reconstruir → entregar à montagem. Gravação e releitura usam substitutos em memória para Storage e Vault; a reconstrução usa DOM e montagem simulados. A lógica de persistência executada veio do fonte fixado, não de uma reimplementação. A ponte real não foi executada.

## 0x09 · EXPANDIR · Prova e limite

| Teste | O que fiz | Resultado observado |
|---|---|---|
| C03-01 | Troquei uma classe sintética de tema. | O conteúdo serializado permaneceu idêntico. Isso não testa a cascata CSS. |
| C03-02 | Salvei, mudei a aba ativa na memória e reli a cópia gravada. | A leitura recuperou o ID da janela e a aba ativa gravada. Isso não testa uma troca de aba pela interface. |
| C03-03 | Reconstruí a sessão a partir do registro relido. | Recuperou 600 px e encaminhou à montagem HTML com o mesmo SHA-256 da entrada. Isso não prova renderização nem isolamento do iframe. |

## 0x07 · SELAR · Estado da evidência

**PASS** nas três asserções locais. **NOT_RUN** no navegador e Android para este ensaio; temas reais, recarga de página, IndexedDB real, login e áudio não foram exercitados. A cadeia já é legível: receber não é gravar; gravar não é restaurar; encaminhar não é renderizar. Para fechar a próxima prova, repetir com uma sessão descartável no Chrome, alternar o tema real, trocar abas e recarregar, comparando o conteúdo e o estado antes/depois sem capturar chaves ou dados pessoais.

[Resultado sanitizado](evidencia.json) · [Procedimento de reprodução](teste.cjs.txt) · [Manifesto SHA-256](SHA256.txt).

Para reproduzir: salve a versão fixada de `46-08-persistence.js` como `original.js`, copie `teste.cjs.txt` para `teste.cjs` e rode `node teste.cjs` na mesma pasta. O digest do módulo e da entrada aparece no log.

∴ SELO NEXUS · VERDADE × INTEGRAR ÷ Δ → MANIFESTAÇÃO
