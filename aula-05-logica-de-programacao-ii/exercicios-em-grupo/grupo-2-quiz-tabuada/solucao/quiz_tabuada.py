# Grupo 2 – Quiz da tabuada (solução)
#
# Algoritmo em português:
#   Acertos começa em 0
#   Repetir 5 vezes:
#       Sortear dois números de 1 a 10
#       Perguntar quanto é um vezes o outro
#       Se a resposta estiver certa: mostrar "Certo!" e somar 1 ponto
#       Senão: mostrar a resposta correta
#   Mostrar quantos acertos
#   Escolher a mensagem final de acordo com os acertos

# import traz para o nosso programa ferramentas prontas do Python.
# O módulo random serve para sortear números.
import random

print('=== QUIZ DA TABUADA ===')

# Contador de acertos: criado ANTES do laço, valendo 0.
acertos = 0

# for com range(1, 6) repete 5 vezes: pergunta vale 1, 2, 3, 4 e 5.
# (o range para ANTES do 6). Usamos for porque sabemos quantas vezes repetir.
for pergunta in range(1, 6):
    # O sorteio fica DENTRO do laço, assim cada pergunta tem números novos.
    numero1 = random.randint(1, 10)  # sorteia de 1 a 10 (inclui o 10)
    numero2 = random.randint(1, 10)

    # O computador calcula a resposta certa para depois comparar.
    resposta_certa = numero1 * numero2

    # int() transforma o texto digitado em número inteiro,
    # senão '56' (texto) nunca seria igual a 56 (número).
    resposta = int(input(f'Pergunta {pergunta}: quanto é {numero1} x {numero2}? '))

    # == compara se dois valores são iguais (= sozinho é para guardar valor).
    if resposta == resposta_certa:
        print('Certo!')
        acertos = acertos + 1
    else:
        print(f'Errado! A resposta era {resposta_certa}.')

# Fora do laço (sem recuo): só executa depois das 5 perguntas.
print()
print(f'Você acertou {acertos} de 5.')

# O if/elif/else testa de cima para baixo e para no primeiro que der verdadeiro.
if acertos == 5:
    print('Perfeito! Você é fera na tabuada!')
elif acertos >= 3:
    # Só chega aqui se NÃO for 5, então >= 3 significa "3 ou 4".
    print('Muito bem! Continue treinando.')
else:
    # Sobrou: 0, 1 ou 2 acertos.
    print('Vamos estudar mais a tabuada!')
