# Grupo 4 – Votação do lanche

A turma vai escolher o lanche da festa de encerramento. Vamos criar o programa da votação.

## Opções

| Número | Lanche |
|--------|--------|
| 1 | Pizza |
| 2 | Hambúrguer |
| 3 | Cachorro-quente |

## O que o programa deve fazer

1. Perguntar **quantas pessoas** vão votar.
2. Pedir o voto de **cada pessoa** (pessoa 1, pessoa 2, …).
3. Contar os votos de cada lanche.
   Se o número digitado não for 1, 2 ou 3, contar como **voto nulo**.
4. No final, mostrar o total de votos de cada opção e de votos nulos.
5. Mostrar qual lanche **venceu**.

## Requisitos

- [ ] Usar um **laço** para receber os votos
- [ ] Usar **condições** para contar cada voto no lanche certo
- [ ] Tratar o voto nulo
- [ ] Usar **condições** para descobrir o vencedor

## Exemplo de execução

```
=== VOTAÇÃO DO LANCHE ===
1 - Pizza
2 - Hambúrguer
3 - Cachorro-quente

Quantas pessoas vão votar? 5
Voto da pessoa 1: 1
Voto da pessoa 2: 2
Voto da pessoa 3: 1
Voto da pessoa 4: 7
Voto da pessoa 5: 3

=== RESULTADO ===
Pizza: 2 voto(s)
Hambúrguer: 1 voto(s)
Cachorro-quente: 1 voto(s)
Nulos: 1 voto(s)

O lanche escolhido foi: Pizza 🎉
```

## Desafio extra

Tratar o **empate**: se dois ou mais lanches tiverem o mesmo número de votos
e esse for o maior número, mostrar `Deu empate! Vamos votar de novo.`

## Dica

Crie uma variável contadora para cada opção antes do laço, todas valendo `0`:
`pizza`, `hamburguer`, `cachorro_quente`, `nulos`.
