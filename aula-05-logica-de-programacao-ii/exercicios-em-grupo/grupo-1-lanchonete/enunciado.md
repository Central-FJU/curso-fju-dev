# Grupo 1 – Lanchonete

A lanchonete do curso precisa de um programa para registrar os pedidos.

## Cardápio

| Código | Item | Preço |
|--------|------|-------|
| 1 | Pão de queijo | R$ 5,00 |
| 2 | Suco | R$ 7,00 |
| 3 | Sanduíche | R$ 12,00 |
| 0 | Finalizar pedido | — |

## O que o programa deve fazer

1. Mostrar o cardápio.
2. Perguntar o código do item **repetidamente**, até o cliente digitar `0`.
3. A cada item escolhido, somar o preço ao total e mostrar o nome do item adicionado.
4. Se o código não existir, mostrar `Opção inválida!` e perguntar de novo.
5. Ao finalizar, mostrar quantos itens foram pedidos e o valor total.
6. Se o total for **R$ 30,00 ou mais**, dar **10% de desconto** e mostrar o valor final.

## Requisitos

- [ ] Usar um **laço** para repetir as perguntas
- [ ] Usar **condições** para identificar o item escolhido
- [ ] Tratar a opção inválida
- [ ] Aplicar o desconto somente quando o total chegar a R$ 30,00

## Exemplo de execução

```
=== LANCHONETE ===
1 - Pão de queijo  R$ 5.00
2 - Suco           R$ 7.00
3 - Sanduíche      R$ 12.00
0 - Finalizar pedido

Código do item: 3
Sanduíche adicionado!
Código do item: 3
Sanduíche adicionado!
Código do item: 9
Opção inválida!
Código do item: 2
Suco adicionado!
Código do item: 0

Itens pedidos: 3
Total: R$ 31.00
Desconto de 10%: R$ 3.10
Total a pagar: R$ 27.90
```

## Desafio extra

Se o pedido terminar sem nenhum item, mostrar `Nenhum item pedido.` em vez do resumo.

## Dica

Comece com duas variáveis antes do laço: uma para o **total** e outra para a **quantidade de itens**, as duas valendo `0`.
