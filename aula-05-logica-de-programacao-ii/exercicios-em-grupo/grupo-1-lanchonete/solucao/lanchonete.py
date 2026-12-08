# Grupo 1 – Lanchonete (solução)
#
# Algoritmo em português:
#   Mostrar o cardápio
#   Total começa em 0 e quantidade de itens começa em 0
#   Repetir:
#       Perguntar o código do item
#       Se for 0: parar de repetir
#       Se for 1, 2 ou 3: somar o preço e contar mais um item
#       Senão: avisar que a opção é inválida
#   Mostrar a quantidade de itens e o total
#   Se o total for 30 ou mais: dar 10% de desconto

# 1. Mostrar o cardápio
print('=== LANCHONETE ===')
print('1 - Pão de queijo  R$ 5.00')
print('2 - Suco           R$ 7.00')
print('3 - Sanduíche      R$ 12.00')
print('0 - Finalizar pedido')
print()  # print() vazio pula uma linha

# Variáveis que vão "acumulando" valores durante o laço.
# Elas são criadas ANTES do laço; se fossem criadas dentro,
# voltariam a ser 0 a cada repetição.
total = 0
quantidade = 0

# 2. while True repete "para sempre"... até encontrar um break.
# Usamos while (e não for) porque não sabemos quantos itens o cliente vai pedir.
while True:
    codigo = int(input('Código do item: '))

    # 3. Condições para descobrir qual item foi escolhido
    if codigo == 0:
        break  # sai do laço e continua o programa depois do while
    elif codigo == 1:
        total = total + 5           # soma o preço ao que já tinha
        quantidade = quantidade + 1  # conta mais um item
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
        # 4. Qualquer outro número cai aqui. Não somamos nada
        # e o laço volta para o início, perguntando de novo.
        print('Opção inválida!')

# 5. Daqui para baixo o laço já terminou (o cliente digitou 0)
print()
print('Itens pedidos:', quantidade)

# f'...' permite colocar variáveis dentro do texto usando { }.
# O :.2f mostra o número com 2 casas decimais (31 vira 31.00).
print(f'Total: R$ {total:.2f}')

# 6. O desconto só acontece se o total chegar a 30 (>= quer dizer "maior ou igual")
if total >= 30:
    desconto = total * 10 / 100     # 10% do total
    total_final = total - desconto
    print(f'Desconto de 10%: R$ {desconto:.2f}')
    print(f'Total a pagar: R$ {total_final:.2f}')
# Sem else: se o total for menor que 30, não há nada a mais para mostrar.
