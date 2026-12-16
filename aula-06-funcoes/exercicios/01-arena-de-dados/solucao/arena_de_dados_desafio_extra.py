# Arena de dados (solução com o DESAFIO EXTRA)
#
# Novidade: a função mostrar_placar recebe PARÂMETROS.
# Parâmetros são valores que entregamos para a função usar,
# escritos dentro dos parênteses.

import random


def mostrar_menu():
    print()
    print('1 - Jogar uma rodada')
    print('2 - Ver placar')
    print('0 - Sair')


def rolar_dado():
    numero = random.randint(1, 6)
    return numero


# DESAFIO EXTRA: função com parâmetros.
# Quando chamamos  mostrar_placar(rodadas, vitorias, derrotas, empates),
# cada valor entra, na ordem, no parâmetro correspondente.
# Dentro da função usamos esses nomes como variáveis normais.
#
# A função só conhece o que recebe pelos parâmetros, por isso
# entregamos também maior_soma e total_pontos (usados na média).
def mostrar_placar(rodadas, vitorias, derrotas, empates, maior_soma, total_pontos):
    print('=== PLACAR ===')
    if rodadas == 0:
        print('Nenhuma rodada jogada ainda.')
    else:
        media = total_pontos / rodadas
        print('Rodadas:', rodadas)
        print(f'Vitórias: {vitorias} | Derrotas: {derrotas} | Empates: {empates}')
        print('Sua maior soma:', maior_soma)
        print(f'Sua média: {media:.1f} pontos por rodada')


print('=== ARENA DE DADOS ===')

rodadas = 0
vitorias = 0
derrotas = 0
empates = 0
total_pontos = 0
maior_soma = 0

while True:
    mostrar_menu()
    opcao = int(input('Escolha: '))

    if opcao == 0:
        break

    elif opcao == 1:
        pontos_jogador = 0
        pontos_computador = 0

        for lance in range(1, 4):
            dado_jogador = rolar_dado()
            dado_computador = rolar_dado()
            print(f'Lance {lance}: você tirou {dado_jogador} | computador tirou {dado_computador}')
            pontos_jogador = pontos_jogador + dado_jogador
            pontos_computador = pontos_computador + dado_computador

        print(f'Você: {pontos_jogador} pontos | Computador: {pontos_computador} pontos')

        if pontos_jogador > pontos_computador:
            print('Você venceu a rodada! 🎉')
            vitorias = vitorias + 1
        elif pontos_jogador < pontos_computador:
            print('O computador venceu a rodada.')
            derrotas = derrotas + 1
        else:
            print('Empate!')
            empates = empates + 1

        rodadas = rodadas + 1
        total_pontos = total_pontos + pontos_jogador

        if pontos_jogador > maior_soma:
            maior_soma = pontos_jogador

    elif opcao == 2:
        # Toda a parte do placar agora cabe em UMA linha:
        # a função faz o trabalho, e o menu fica mais fácil de ler.
        mostrar_placar(rodadas, vitorias, derrotas, empates, maior_soma, total_pontos)

    else:
        print('Opção inválida!')

if vitorias > derrotas:
    print('Você é o campeão da arena! 🏆')
elif vitorias == derrotas:
    print('Terminou empatado! 🤝')
else:
    print('O computador venceu desta vez. 🤖')
