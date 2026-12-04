# Grupo 2 – Quiz da tabuada

Vamos criar um jogo de perguntas para treinar a tabuada.

## O que o programa deve fazer

1. Fazer **5 perguntas** de multiplicação.
2. Em cada pergunta, sortear dois números de **1 a 10**.
3. Ler a resposta do jogador.
4. Se acertar, mostrar `Certo!` e contar um ponto.
   Se errar, mostrar `Errado! A resposta era ...`.
5. No final, mostrar quantas perguntas o jogador acertou e uma mensagem de acordo com os pontos:

| Acertos | Mensagem |
|---------|----------|
| 5 | Perfeito! Você é fera na tabuada! |
| 3 ou 4 | Muito bem! Continue treinando. |
| 0 a 2 | Vamos estudar mais a tabuada! |

## Requisitos

- [ ] Usar um **laço** para fazer as 5 perguntas
- [ ] Sortear números diferentes a cada pergunta
- [ ] Usar **condições** para conferir a resposta
- [ ] Usar **condições** para escolher a mensagem final

## Exemplo de execução

Os números mudam a cada execução, porque são sorteados.

```
=== QUIZ DA TABUADA ===
Pergunta 1: quanto é 7 x 8? 56
Certo!
Pergunta 2: quanto é 3 x 9? 24
Errado! A resposta era 27.
Pergunta 3: quanto é 6 x 6? 36
Certo!
Pergunta 4: quanto é 9 x 4? 36
Certo!
Pergunta 5: quanto é 2 x 5? 10
Certo!

Você acertou 4 de 5.
Muito bem! Continue treinando.
```

## Desafio extra

Perguntar no início **quantas perguntas** o jogador quer responder e ajustar a mensagem final.

## Dica

Para sortear um número de 1 a 10:

```python
import random
numero = random.randint(1, 10)
```
