# Passo 3 – Usando a função dentro do laço while
#
# Juntando a função com o que já conhecemos da Aula 05:
# while True + if/elif/else + break (igual à Lanchonete do Grupo 1).
# Esta é a "estrutura" do jogo Arena de dados: os alunos completam
# as opções 1 e 2 no exercício.

def mostrar_menu():
    print()
    print('1 - Jogar uma rodada')
    print('2 - Ver placar')
    print('0 - Sair')


print('=== ARENA DE DADOS ===')

# O menu se repete até o jogador escolher 0.
while True:
    mostrar_menu()  # a cada volta do laço, a função mostra o menu
    opcao = int(input('Escolha: '))

    if opcao == 0:
        break  # sai do while
    elif opcao == 1:
        print('Aqui vai a rodada (vocês vão programar no exercício).')
    elif opcao == 2:
        print('Aqui vai o placar (vocês vão programar no exercício).')
    else:
        print('Opção inválida!')

print('Até a próxima!')

# Repare como o laço ficou fácil de ler: "mostrar o menu" virou UMA linha
# com um nome que explica o que ela faz.
