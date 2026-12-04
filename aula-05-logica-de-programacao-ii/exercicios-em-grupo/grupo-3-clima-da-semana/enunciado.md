# Grupo 3 – Clima da semana

Vamos criar um programa que analisa as temperaturas de uma semana.

## O que o programa deve fazer

1. Pedir a temperatura de **cada um dos 7 dias** da semana (dia 1, dia 2, … dia 7).
2. Logo depois de cada temperatura, classificar o dia:

| Temperatura | Classificação |
|-------------|---------------|
| menor que 18 °C | Frio 🥶 |
| de 18 °C a 27 °C | Agradável 🙂 |
| maior que 27 °C | Quente 🥵 |

3. No final, mostrar:
   - a **média** das temperaturas da semana
   - a **maior** temperatura
   - quantos dias foram **quentes**
4. Se houve **4 dias quentes ou mais**, mostrar `Semana de calor! Beba bastante água.`

## Requisitos

- [ ] Usar um **laço** para ler as 7 temperaturas
- [ ] Usar **condições** para classificar cada dia
- [ ] Calcular a média e encontrar a maior temperatura
- [ ] Usar **condição** para a mensagem final

## Exemplo de execução

```
=== CLIMA DA SEMANA ===
Temperatura do dia 1: 25
Agradável 🙂
Temperatura do dia 2: 30
Quente 🥵
Temperatura do dia 3: 31
Quente 🥵
Temperatura do dia 4: 16
Frio 🥶
Temperatura do dia 5: 29
Quente 🥵
Temperatura do dia 6: 33
Quente 🥵
Temperatura do dia 7: 22
Agradável 🙂

Média da semana: 26.6 °C
Maior temperatura: 33.0 °C
Dias quentes: 4
Semana de calor! Beba bastante água.
```

## Desafio extra

Mostrar também a **menor** temperatura e em **qual dia** aconteceu a maior.

## Dicas

- Para a média, vá **somando** as temperaturas dentro do laço e divida por 7 no final.
- Para a maior temperatura, guarde a primeira em uma variável e, a cada novo dia,
  compare: se a nova for maior, troque.
- Use `float(input(...))` para aceitar temperaturas com vírgula decimal, como `25.5`.
