# Grupo 4 – Votação do lanche (solução com o DESAFIO EXTRA)
#
# Trata o EMPATE: se dois ou mais lanches tiverem o mesmo número de votos
# e esse for o maior número, mostra 'Deu empate! Vamos votar de novo.'

print('=== VOTAÇÃO DO LANCHE ===')
print('1 - Pizza')
print('2 - Hambúrguer')
print('3 - Cachorro-quente')
print()

quantidade_pessoas = int(input('Quantas pessoas vão votar? '))

pizza = 0
hamburguer = 0
cachorro_quente = 0
nulos = 0

for pessoa in range(1, quantidade_pessoas + 1):
    voto = int(input(f'Voto da pessoa {pessoa}: '))

    if voto == 1:
        pizza = pizza + 1
    elif voto == 2:
        hamburguer = hamburguer + 1
    elif voto == 3:
        cachorro_quente = cachorro_quente + 1
    else:
        nulos = nulos + 1

print()
print('=== RESULTADO ===')
print(f'Pizza: {pizza} voto(s)')
print(f'Hambúrguer: {hamburguer} voto(s)')
print(f'Cachorro-quente: {cachorro_quente} voto(s)')
print(f'Nulos: {nulos} voto(s)')
print()

# Passo 1: descobrir qual é o MAIOR número de votos
# (mesma técnica do "maior temperatura": começa com um e troca se achar maior).
maior = pizza
if hamburguer > maior:
    maior = hamburguer
if cachorro_quente > maior:
    maior = cachorro_quente

# Passo 2: contar quantos lanches têm esse maior número de votos.
empatados = 0
if pizza == maior:
    empatados = empatados + 1
if hamburguer == maior:
    empatados = empatados + 1
if cachorro_quente == maior:
    empatados = empatados + 1
# Repare: aqui são três if separados (e não elif),
# porque queremos testar TODOS os lanches, não parar no primeiro.

# Passo 3: decidir o que mostrar.
if maior == 0:
    # Ninguém votou em lanche nenhum (só nulos, ou 0 pessoas).
    print('Nenhum voto válido. Vamos votar de novo.')
elif empatados > 1:
    print('Deu empate! Vamos votar de novo.')
else:
    # Só um lanche tem o maior número de votos: ele é o vencedor.
    if pizza == maior:
        vencedor = 'Pizza'
    elif hamburguer == maior:
        vencedor = 'Hambúrguer'
    else:
        vencedor = 'Cachorro-quente'
    print(f'O lanche escolhido foi: {vencedor} 🎉')
