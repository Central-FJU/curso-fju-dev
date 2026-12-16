# Passo 2 – A solução: criar a função mostrar_menu com def
#
# def = "definir". Estamos ensinando ao Python um comando NOVO.
#
#   def mostrar_menu():      <- def + nome da função + () + dois-pontos
#       print(...)           <- comandos COM RECUO fazem parte da função
#
# Regras do nome: igual ao de variáveis (sem espaço, sem acento, use _ ).

def mostrar_menu():
    print()
    print('1 - Jogar uma rodada')
    print('2 - Ver placar')
    print('0 - Sair')

# Até aqui NADA apareceu na tela!
# Definir a função é como escrever uma receita: ela só é "feita"
# quando alguém pede. Para pedir, escrevemos o nome com parênteses.

print('=== ARENA DE DADOS ===')

mostrar_menu()   # CHAMANDO a função: o Python executa os 4 prints dela

print('... o jogador jogou uma rodada ...')

mostrar_menu()   # chamando de novo: uma linha em vez de quatro

print('... o jogador viu o placar ...')

mostrar_menu()

# Agora, para trocar "Jogar uma rodada" por "Jogar",
# mudamos em UM lugar só: dentro da função.
#
# Experimentos para fazer com a turma:
#   1. Apague os parênteses de uma chamada (mostrar_menu). O que acontece?
#      -> Nada aparece: sem () o Python não executa a função.
#   2. Mova a definição (def) para o FINAL do arquivo. O que acontece?
#      -> NameError: a função precisa ser definida ANTES de ser chamada.
#   3. Tire o recuo do último print da função. O que acontece?
#      -> '0 - Sair' passa a aparecer só uma vez, fora da função.
