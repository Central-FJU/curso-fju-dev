# Passo 1 – O problema: código repetido
#
# Imagine que o menu precisa aparecer várias vezes no programa.
# Sem funções, temos que COPIAR os mesmos prints toda vez.

print('=== ARENA DE DADOS ===')

# Primeira vez que o menu aparece
print()
print('1 - Jogar uma rodada')
print('2 - Ver placar')
print('0 - Sair')

print('... o jogador jogou uma rodada ...')

# Segunda vez: os MESMOS 4 prints, copiados
print()
print('1 - Jogar uma rodada')
print('2 - Ver placar')
print('0 - Sair')

print('... o jogador viu o placar ...')

# Terceira vez: copiados de novo
print()
print('1 - Jogar uma rodada')
print('2 - Ver placar')
print('0 - Sair')

# Pergunta para a turma:
#   E se quisermos trocar "Jogar uma rodada" por "Jogar"?
#   Teríamos que mudar em 3 lugares (e é fácil esquecer um).
# A solução é dar um NOME para esse bloco de código: criar uma FUNÇÃO.
