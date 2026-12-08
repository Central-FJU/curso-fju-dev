# Grupo 1 – Lanchonete (solução com o DESAFIO EXTRA)
#
# Igual à solução principal, mas se o cliente digitar 0 logo de cara
# (sem pedir nada), mostra 'Nenhum item pedido.' em vez do resumo.

print('=== LANCHONETE ===')
print('1 - Pão de queijo  R$ 5.00')
print('2 - Suco           R$ 7.00')
print('3 - Sanduíche      R$ 12.00')
print('0 - Finalizar pedido')
print()

total = 0
quantidade = 0

while True:
    codigo = int(input('Código do item: '))

    if codigo == 0:
        break
    elif codigo == 1:
        total = total + 5
        quantidade = quantidade + 1
        print('Pão de queijo adicionado!')
    elif codigo == 2:
        total = total + 7
        quantidade = quantidade + 1
        print('Suco adicionado!')
    elif codigo == 3:
        total = total + 12
        quantidade = quantidade + 1
        print('Sanduíche adicionado!')
    else:
        print('Opção inválida!')

print()

# DESAFIO EXTRA: a variável quantidade nos diz se algum item foi pedido.
# Se ela continua 0, o cliente não escolheu nada.
if quantidade == 0:
    print('Nenhum item pedido.')
else:
    # Todo o resumo fica DENTRO do else (repare no recuo/indentação).
    print('Itens pedidos:', quantidade)
    print(f'Total: R$ {total:.2f}')

    # Um if dentro de outro if/else: isso se chama condição "aninhada".
    if total >= 30:
        desconto = total * 10 / 100
        total_final = total - desconto
        print(f'Desconto de 10%: R$ {desconto:.2f}')
        print(f'Total a pagar: R$ {total_final:.2f}')
