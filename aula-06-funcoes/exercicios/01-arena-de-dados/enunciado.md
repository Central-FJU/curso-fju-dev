# Arena de dados (exercício em sala – 1h)

Vamos criar um jogo de dados contra o computador, juntando **tudo** o que usamos nos exercícios em grupo
(menu com `while`, condições, `for`, `random`, contadores, soma, maior valor e média)
e aprendendo uma coisa nova: **criar as nossas próprias funções com `def`**.

## Como vai ser a aula

| Tempo | O que fazer |
|-------|-------------|
| 10 min | Professor apresenta o `def` (parte 1 deste enunciado) |
| 35 min | Vocês programam o jogo (partes 2 e 3) |
| 15 min | Correção juntos e apresentação de quem quiser mostrar |

## Parte 1 – O que é uma função?

Vocês já usam funções o tempo todo: `print()`, `input()`, `int()`, `random.randint()`.
Alguém criou essas funções e deu um **nome** para um bloco de código. Agora **vocês** vão criar as suas.

### Função que só executa comandos

```python
def mostrar_menu():
    print('1 - Jogar uma rodada')
    print('2 - Ver placar')
    print('0 - Sair')

mostrar_menu()   # aqui a função é USADA (chamada)
mostrar_menu()   # pode chamar quantas vezes quiser
```

- `def` quer dizer **definir**: estamos ensinando ao Python um comando novo chamado `mostrar_menu`.
- Os comandos **com recuo** (4 espaços) fazem parte da função, igual ao `if`, `for` e `while`.
- Só **definir** a função não faz nada aparecer: ela roda quando é **chamada**, escrevendo `mostrar_menu()`.
- A função precisa ser definida **antes** (mais acima no código) de ser chamada.

### Função que devolve um valor (`return`)

```python
def dobro_de_sete():
    resultado = 7 * 2
    return resultado   # devolve o valor para quem chamou

valor = dobro_de_sete()   # valor recebe 14
print(valor)
```

- `return` **devolve** um valor. É assim que `input()` devolve o que você digitou
  e `random.randint(1, 6)` devolve o número sorteado.
- Quando o Python chega no `return`, a função termina.

## Parte 2 – A função que vocês vão criar

Crie a função `rolar_dado()`. Ela deve **sortear um número de 1 a 6** e **devolver** esse número com `return`.

Teste antes de seguir:

```python
print(rolar_dado())
print(rolar_dado())
print(rolar_dado())
```

Se aparecerem três números entre 1 e 6 (que mudam a cada execução), a função está pronta. 🎲

## Parte 3 – O jogo

### O que o programa deve fazer

1. Mostrar o menu usando a função `mostrar_menu()`, **repetidamente**, até o jogador escolher `0`.
2. **Opção 1 – Jogar uma rodada:**
   - O jogador e o computador lançam o dado **3 vezes** cada um, usando a função `rolar_dado()`.
   - Mostrar o resultado de cada lance e somar os pontos de cada um.
   - Quem somar mais pontos vence a rodada. Se os pontos forem iguais, é empate.
   - Contar as **vitórias**, **derrotas** e **empates** do jogador.
3. **Opção 2 – Ver placar:** mostrar quantas rodadas foram jogadas, as vitórias, derrotas e empates,
   a **maior** soma que o jogador já fez em uma rodada e a **média** de pontos do jogador por rodada.
   Se nenhuma rodada foi jogada, mostrar `Nenhuma rodada jogada ainda.`
4. **Opção 0 – Sair:** encerrar o laço e mostrar a mensagem final:

| Situação | Mensagem |
|----------|----------|
| mais vitórias que derrotas | Você é o campeão da arena! 🏆 |
| vitórias iguais às derrotas | Terminou empatado! 🤝 |
| mais derrotas que vitórias | O computador venceu desta vez. 🤖 |

5. Qualquer outra opção: mostrar `Opção inválida!`.

### Requisitos

- [ ] Criar e usar a função `mostrar_menu()`
- [ ] Criar e usar a função `rolar_dado()` com `return`
- [ ] Usar `while` para o menu e `break` para sair
- [ ] Usar `for` para os 3 lances da rodada
- [ ] Usar condições para o menu, para o vencedor da rodada e para a mensagem final
- [ ] Usar contadores (vitórias, derrotas, empates, rodadas) e somas (pontos)
- [ ] Encontrar a maior soma e calcular a média

### Exemplo de execução

Os números mudam a cada execução, porque são sorteados.

```
=== ARENA DE DADOS ===

1 - Jogar uma rodada
2 - Ver placar
0 - Sair
Escolha: 1
Lance 1: você tirou 5 | computador tirou 2
Lance 2: você tirou 3 | computador tirou 6
Lance 3: você tirou 6 | computador tirou 1
Você: 14 pontos | Computador: 9 pontos
Você venceu a rodada! 🎉

1 - Jogar uma rodada
2 - Ver placar
0 - Sair
Escolha: 1
Lance 1: você tirou 2 | computador tirou 4
Lance 2: você tirou 1 | computador tirou 5
Lance 3: você tirou 4 | computador tirou 3
Você: 7 pontos | Computador: 12 pontos
O computador venceu a rodada.

1 - Jogar uma rodada
2 - Ver placar
0 - Sair
Escolha: 2
=== PLACAR ===
Rodadas: 2
Vitórias: 1 | Derrotas: 1 | Empates: 0
Sua maior soma: 14
Sua média: 10.5 pontos por rodada

1 - Jogar uma rodada
2 - Ver placar
0 - Sair
Escolha: 7
Opção inválida!

1 - Jogar uma rodada
2 - Ver placar
0 - Sair
Escolha: 0
Terminou empatado! 🤝
```

## Desafio extra

Crie a função `mostrar_placar(rodadas, vitorias, derrotas, empates, maior_soma, total_pontos)`,
que mostra o placar (ou `Nenhuma rodada jogada ainda.`).
Os nomes dentro dos parênteses são **parâmetros**: valores que você entrega para a função usar.

```python
def boas_vindas(nome):
    print('Olá,', nome)

boas_vindas('Ana')     # mostra: Olá, Ana
boas_vindas('Bruno')   # mostra: Olá, Bruno
```

Depois, use a sua função na opção 2 do menu.

## Dicas

- Comece pela **parte 2** e só passe para o jogo quando a `rolar_dado()` estiver funcionando.
- Monte o jogo **aos poucos**: primeiro o menu com `while` e `break`, depois a rodada, depois o placar.
- Todos os contadores e somas são criados **antes** do `while`, valendo `0`.
- Para a média: total de pontos do jogador dividido pelo número de rodadas.
  Cuidado para não dividir por zero!
- Para a maior soma, use a mesma ideia da maior temperatura do Grupo 3
  ([exercícios em grupo da Aula 05](../../../aula-05-logica-de-programacao-ii/exercicios-em-grupo/)).
