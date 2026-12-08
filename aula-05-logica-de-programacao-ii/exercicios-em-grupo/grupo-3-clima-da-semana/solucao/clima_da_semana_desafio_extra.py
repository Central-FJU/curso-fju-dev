# Grupo 3 – Clima da semana (solução com o DESAFIO EXTRA)
#
# Além do exercício principal, mostra:
#   - a MENOR temperatura
#   - em QUAL DIA aconteceu a maior

print('=== CLIMA DA SEMANA ===')

soma = 0
dias_quentes = 0
maior = 0
menor = 0
dia_da_maior = 0  # guarda o número do dia em que a maior aconteceu

for dia in range(1, 8):
    temperatura = float(input(f'Temperatura do dia {dia}: '))

    if temperatura < 18:
        print('Frio 🥶')
    elif temperatura <= 27:
        print('Agradável 🙂')
    else:
        print('Quente 🥵')
        dias_quentes = dias_quentes + 1

    soma = soma + temperatura

    # Maior: quando trocamos o valor, também guardamos o dia.
    if dia == 1 or temperatura > maior:
        maior = temperatura
        dia_da_maior = dia

    # DESAFIO EXTRA – Menor: a mesma ideia da maior, só que com "<".
    # Repare que é um if separado (não elif), porque no dia 1
    # a temperatura é ao mesmo tempo a maior E a menor.
    if dia == 1 or temperatura < menor:
        menor = temperatura

media = soma / 7

print()
print(f'Média da semana: {media:.1f} °C')
print(f'Maior temperatura: {maior:.1f} °C (dia {dia_da_maior})')
print(f'Menor temperatura: {menor:.1f} °C')
print('Dias quentes:', dias_quentes)

if dias_quentes >= 4:
    print('Semana de calor! Beba bastante água.')

# Observação: se duas temperaturas empatarem como maior, fica o PRIMEIRO dia,
# porque usamos ">" (maior) e não ">=" (maior ou igual).
