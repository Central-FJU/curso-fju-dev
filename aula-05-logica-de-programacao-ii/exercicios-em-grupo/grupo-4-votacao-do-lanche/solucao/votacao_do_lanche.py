# Grupo 4 – Votação do lanche (solução)
#
# Algoritmo em português:
#   Mostrar as opções
#   Perguntar quantas pessoas vão votar
#   Todos os contadores começam em 0
#   Repetir uma vez para cada pessoa:
#       Perguntar o voto
#       Somar 1 no contador do lanche escolhido (ou nos nulos)
#   Mostrar o resultado
#   Comparar os contadores para descobrir o vencedor

print('=== VOTAÇÃO DO LANCHE ===')
print('1 - Pizza')
print('2 - Hambúrguer')
print('3 - Cachorro-quente')
print()

quantidade_pessoas = int(input('Quantas pessoas vão votar? '))

# Um contador para cada opção, todos criados ANTES do laço valendo 0.
pizza = 0
hamburguer = 0
cachorro_quente = 0
nulos = 0

# O laço repete uma vez para cada pessoa.
# range(1, quantidade_pessoas + 1) vai de 1 até a quantidade digitada
# (somamos 1 porque o range para ANTES do último número).
for pessoa in range(1, quantidade_pessoas + 1):
    voto = int(input(f'Voto da pessoa {pessoa}: '))

    # Cada voto soma 1 em apenas UM contador.
    if voto == 1:
        pizza = pizza + 1
    elif voto == 2:
        hamburguer = hamburguer + 1
    elif voto == 3:
        cachorro_quente = cachorro_quente + 1
    else:
        # Qualquer número diferente de 1, 2 ou 3 é voto nulo.
        nulos = nulos + 1

# Depois do laço: todos já votaram, hora de mostrar o resultado.
print()
print('=== RESULTADO ===')
print(f'Pizza: {pizza} voto(s)')
print(f'Hambúrguer: {hamburguer} voto(s)')
print(f'Cachorro-quente: {cachorro_quente} voto(s)')
print(f'Nulos: {nulos} voto(s)')
print()

# Descobrir o vencedor comparando os contadores.
# "and" significa "e": as DUAS comparações precisam ser verdadeiras.
# Pizza vence se tiver tantos votos quanto (ou mais que) cada um dos outros.
if pizza >= hamburguer and pizza >= cachorro_quente:
    vencedor = 'Pizza'
elif hamburguer >= cachorro_quente:
    # Se chegou aqui, a Pizza NÃO é a maior.
    # Então basta comparar Hambúrguer com Cachorro-quente.
    vencedor = 'Hambúrguer'
else:
    vencedor = 'Cachorro-quente'

print(f'O lanche escolhido foi: {vencedor} 🎉')

# Observação para a turma: nesta versão, se houver empate, vence o lanche
# que aparece primeiro na lista (Pizza, depois Hambúrguer).
# O desafio extra resolve isso.
