# Três camadas do Nó 17 · IFSW Mônada

Cada camada representa exatamente ⅓ da leitura do nó. Os bytes medem o espaço ocupado no arquivo UTF-8. A unidade decimal também pode ser usada para o mesmo total de 52.089 B = 52,089 kB.

| Camada | Responsabilidade | Exemplo no nó | Bytes no HTML | Parcela dos bytes |
|---|---|---|---:|---:|
| Pai · ⅓ | Estrutura e conteúdo | O cabeçalho, o botão de tema e a janela de sessão identificam o que existe na página. | 49.131 | 94,32% |
| Filho · ⅓ | Apresentação | Os estilos embutidos e as folhas referenciadas definem a aparência. | 2.840 | 5,45% |
| Espírito Santo · ⅓ | Comportamento | Os scripts embutidos e os módulos de abas, áudio e persistência dão resposta aos gestos. | 118 | 0,23% |

## Subdivisão do código

1. **Pai.** Guarde a marcação, as tags, os atributos estruturais, o texto, os comentários e os dados declarativos.
2. **Filho.** Identifique o corpo CSS de cada elemento `style` e o valor dos atributos `style`. Relacione os 41 elementos `link` com `rel=stylesheet`.
3. **Espírito Santo.** Identifique o corpo JavaScript de cada elemento `script` executável e os valores dos atributos de evento, como `onclick`. Relacione os 62 elementos `script` com `src`.

O arquivo `trindade.json` aponta para os bytes no próprio `index.html`. Cada faixa inclui a posição inicial e exclui a final. Uma tag pode participar das três camadas. No exemplo ilustrativo `<button style="color:gold" onclick="abrir()">Abrir</button>`, Filho recebe `color:gold`, Espírito Santo recebe `abrir()` e Pai recebe a marcação e o texto visível. A lista de referências conserva a ordem do documento. O tamanho dos recursos referenciados fica fora da medição do HTML.

## Aplicar a outro nó

Na raiz do repositório, execute o leitor com o caminho de um HTML UTF-8. Para conferir este exemplo no Termux, compare a saída gerada com o mapa publicado.

```bash
python tools/mapa_trindade.py nos/17-ifsw-monada/index.html | diff - nos/17-ifsw-monada/trindade.json
```

Uma comparação idêntica termina com código 0. Para revisar a integridade, ordene todas as faixas pelo início e concatene os trechos originais nessa ordem. O Nó 17 tem 52.089 bytes e SHA-256 `0cead18863948950acd02eea1e286737b1d9fb2739c47c9622d643fd75162bbe`.

O critério para os próximos códigos é identificar uma responsabilidade por camada, indicar os trechos ou recursos que a realizam e medir os bytes à parte. Uma camada implementada inteiramente em arquivo externo mantém sua representação de ⅓ e registra a referência correspondente.
