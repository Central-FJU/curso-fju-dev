# Grupo 2 – Quiz da tabuada (solução com o DESAFIO EXTRA)
#
# O jogador escolhe quantas perguntas quer responder.
# Como o total de perguntas muda, a mensagem final não pode mais usar
# os números fixos 5, 3 e 4. Usamos a PORCENTAGEM de acertos:
#   100%            -> Perfeito!
#   60% ou mais     -> Muito bem!   (3 de 5 = 60%, igual ao exercício original)
#   menos de 60%    -> Vamos estudar mais

import random

print('=== QUIZ DA TABUADA ===')

total_perguntas = int(input('Quantas perguntas você quer responder? '))
print()

acertos = 0

# O range agora usa a variável: vai de 1 até total_perguntas.
# Somamos 1 porque o range para ANTES do último número.
for pergunta in range(1, total_perguntas + 1):
    numero1 = random.randint(1, 10)
    numero2 = random.randint(1, 10)
    resposta_certa = numero1 * numero2

    resposta = int(input(f'Pergunta {pergunta}: quanto é {numero1} x {numero2}? '))

    if resposta == resposta_certa:
        print('Certo!')
        acertos = acertos + 1
    else:
        print(f'Errado! A resposta era {resposta_certa}.')

print()

# Cuidado: se o jogador pedir 0 perguntas, a conta da porcentagem
# dividiria por zero e o programa daria erro. Por isso testamos antes.
if total_perguntas <= 0:
    print('Nenhuma pergunta respondida.')
else:
    print(f'Você acertou {acertos} de {total_perguntas}.')

    porcentagem = acertos * 100 / total_perguntas

    if acertos == total_perguntas:
        print('Perfeito! Você é fera na tabuada!')
    elif porcentagem >= 60:
        print('Muito bem! Continue treinando.')
    else:
        print('Vamos estudar mais a tabuada!')
