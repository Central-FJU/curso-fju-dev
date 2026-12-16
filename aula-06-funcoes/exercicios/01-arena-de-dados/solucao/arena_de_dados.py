# Arena de dados (solução)
#
# Algoritmo em português:
#   Definir a função mostrar_menu: mostra as opções
#   Definir a função rolar_dado: sorteia de 1 a 6 e devolve o número
#   Todos os contadores e somas começam em 0
#   Repetir:
#       Mostrar o menu e perguntar a opção
#       Se 0: sair
#       Se 1: lançar o dado 3 vezes para cada um, somar, ver quem venceu, contar
#       Se 2: mostrar o placar (ou avisar que não houve rodadas)
#       Senão: opção inválida
#   Mostrar a mensagem final de acordo com vitórias e derrotas

import random


# ---------------------------------------------------------------
# FUNÇÕES
# Ficam no começo do programa: o Python precisa conhecer a função
# ANTES de ela ser chamada.
# ---------------------------------------------------------------

# def = "definir". Estamos criando um comando novo chamado mostrar_menu.
# Tudo o que está com recuo embaixo dele faz parte da função.
# Nada acontece aqui: o código só roda quando escrevermos mostrar_menu().
def mostrar_menu():
    print()
    print('1 - Jogar uma rodada')
    print('2 - Ver placar')
    print('0 - Sair')


# Esta é a função que os alunos criam (parte 2 do enunciado).
# return DEVOLVE o número sorteado para quem chamou a função.
# Assim, em  lance = rolar_dado()  a variável lance recebe esse número.
def rolar_dado():
    numero = random.randint(1, 6)
    return numero


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

print('=== ARENA DE DADOS ===')

# Contadores e somas: criados ANTES do laço, valendo 0.
rodadas = 0
vitorias = 0
derrotas = 0
empates = 0
total_pontos = 0  # soma dos pontos do jogador em TODAS as rodadas (para a média)
maior_soma = 0    # maior soma do jogador em uma rodada

# while True: o menu se repete até o jogador escolher 0 (break).
# Usamos while porque não sabemos quantas vezes o jogador vai jogar.
while True:
    mostrar_menu()  # CHAMANDO a função: os 4 prints dela são executados aqui
    opcao = int(input('Escolha: '))

    if opcao == 0:
        break  # sai do while e vai para a mensagem final

    elif opcao == 1:
        # Pontos DESTA rodada: voltam a 0 toda vez que uma rodada começa,
        # por isso ficam DENTRO do elif (e não antes do while).
        pontos_jogador = 0
        pontos_computador = 0

        # for: sabemos que são exatamente 3 lances. lance vale 1, 2 e 3.
        for lance in range(1, 4):
            # Cada chamada de rolar_dado() sorteia um número NOVO.
            dado_jogador = rolar_dado()
            dado_computador = rolar_dado()
            print(f'Lance {lance}: você tirou {dado_jogador} | computador tirou {dado_computador}')

            # Acumulando os pontos de cada um.
            pontos_jogador = pontos_jogador + dado_jogador
            pontos_computador = pontos_computador + dado_computador

        # Depois do for (recuo do elif): os 3 lances já aconteceram.
        print(f'Você: {pontos_jogador} pontos | Computador: {pontos_computador} pontos')

        # Quem venceu a rodada?
        if pontos_jogador > pontos_computador:
            print('Você venceu a rodada! 🎉')
            vitorias = vitorias + 1
        elif pontos_jogador < pontos_computador:
            print('O computador venceu a rodada.')
            derrotas = derrotas + 1
        else:
            # Nem maior nem menor: só pode ser igual.
            print('Empate!')
            empates = empates + 1

        # Atualiza as informações do placar.
        rodadas = rodadas + 1
        total_pontos = total_pontos + pontos_jogador

        # Mesma ideia da maior temperatura (Grupo 3):
        # se a soma desta rodada for maior que a maior até agora, troca.
        # (como a menor soma possível é 3, começar com 0 funciona.)
        if pontos_jogador > maior_soma:
            maior_soma = pontos_jogador

    elif opcao == 2:
        print('=== PLACAR ===')
        # Antes de calcular a média, conferimos se houve rodadas,
        # porque dividir por zero dá erro no Python.
        if rodadas == 0:
            print('Nenhuma rodada jogada ainda.')
        else:
            media = total_pontos / rodadas
            print('Rodadas:', rodadas)
            print(f'Vitórias: {vitorias} | Derrotas: {derrotas} | Empates: {empates}')
            print('Sua maior soma:', maior_soma)
            print(f'Sua média: {media:.1f} pontos por rodada')  # :.1f = 1 casa decimal

    else:
        print('Opção inválida!')

# Fora do while: só chega aqui depois do break (opção 0).
if vitorias > derrotas:
    print('Você é o campeão da arena! 🏆')
elif vitorias == derrotas:
    print('Terminou empatado! 🤝')
else:
    print('O computador venceu desta vez. 🤖')
