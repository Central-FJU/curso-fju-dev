# Grupo 3 – Clima da semana (solução)
#
# Algoritmo em português:
#   Soma começa em 0 e dias quentes começa em 0
#   Repetir para os dias 1 a 7:
#       Perguntar a temperatura do dia
#       Classificar: frio, agradável ou quente (se quente, contar)
#       Somar a temperatura
#       Se for o primeiro dia ou for maior que a maior até agora: guardar como maior
#   Calcular a média (soma dividida por 7)
#   Mostrar média, maior temperatura e dias quentes
#   Se tiver 4 ou mais dias quentes: mostrar o aviso de calor

print('=== CLIMA DA SEMANA ===')

soma = 0          # vai acumulando as temperaturas para calcular a média
dias_quentes = 0  # contador de dias acima de 27 °C
maior = 0         # vai guardar a maior temperatura (o valor certo entra no dia 1)

# for com range(1, 8): dia vale 1, 2, 3, 4, 5, 6 e 7.
for dia in range(1, 8):
    # float() aceita números com casas decimais, como 25.5
    temperatura = float(input(f'Temperatura do dia {dia}: '))

    # Classificação do dia. As condições são testadas em ordem:
    if temperatura < 18:
        print('Frio 🥶')
    elif temperatura <= 27:
        # Só chega aqui se NÃO for menor que 18,
        # então isso significa "de 18 a 27".
        print('Agradável 🙂')
    else:
        # Sobrou: maior que 27.
        print('Quente 🥵')
        dias_quentes = dias_quentes + 1

    # Acumula a soma para calcular a média no final.
    soma = soma + temperatura

    # Encontrar a maior temperatura:
    # - no dia 1, a primeira temperatura é a maior que conhecemos até agora;
    # - nos outros dias, se a nova for maior, ela passa a ser a maior.
    # O "or" significa "ou": basta uma das condições ser verdadeira.
    if dia == 1 or temperatura > maior:
        maior = temperatura

# Depois do laço: já temos todas as 7 temperaturas.
media = soma / 7

print()
# :.1f mostra o número com 1 casa decimal (26.571... vira 26.6)
print(f'Média da semana: {media:.1f} °C')
print(f'Maior temperatura: {maior:.1f} °C')
print('Dias quentes:', dias_quentes)

if dias_quentes >= 4:
    print('Semana de calor! Beba bastante água.')
