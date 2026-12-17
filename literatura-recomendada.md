# Literatura recomendada

Livros e materiais de leitura que aprofundam os temas das aulas do **FJU Dev**.
A primeira seção lista todos os títulos, cada um com um **ID**. A segunda mostra, aula por aula, quais
IDs usar. Para vídeos, veja [links-uteis.md](links-uteis.md).

**Legenda:** 🆓 gratuito e online · 🇧🇷 tem edição em português · 🎓 mais aprofundado (ideal para a equipe de instrutores)

---

## 1. Livros

| ID | Título | Autor(es) | Editora / acesso | |
|----|--------|-----------|------------------|-|
| **L01** | Ciência da Computação: Uma Visão Abrangente | J. Glenn Brookshear | Bookman | 🇧🇷 |
| **L02** | Code: The Hidden Language of Computer Hardware and Software (2ª ed., 2022) | Charles Petzold | Microsoft Press (edição em inglês) | |
| **L03** | Algoritmos para Viver | Brian Christian e Tom Griffiths | Companhia das Letras | 🇧🇷 |
| **L04** | Organização Estruturada de Computadores | Andrew S. Tanenbaum | Pearson | 🇧🇷 🎓 |
| **L05** | Sistemas Operacionais Modernos | Andrew S. Tanenbaum | Pearson | 🇧🇷 🎓 |
| **L06** | Redes de Computadores e a Internet: Uma Abordagem Top-Down | James Kurose e Keith Ross | Pearson | 🇧🇷 🎓 |
| **L07** | MDN Web Docs – Aprendendo desenvolvimento web | Mozilla | [developer.mozilla.org/pt-BR/docs/Learn](https://developer.mozilla.org/pt-BR/docs/Learn) | 🆓 🇧🇷 |
| **L08** | Use a Cabeça! HTML e CSS | Elisabeth Robson e Eric Freeman | Alta Books | 🇧🇷 |
| **L09** | Entendendo Algoritmos | Aditya Y. Bhargava | Novatec | 🇧🇷 |
| **L10** | CS Unplugged (atividades de computação sem computador) | Tim Bell e outros | [csunplugged.org](https://www.csunplugged.org) | 🆓 |
| **L11** | Introdução à Programação com Python | Nilo Ney Coutinho Menezes | Novatec | 🇧🇷 |
| **L12** | Pense em Python | Allen B. Downey | Novatec · [tradução online](https://penseallen.github.io/PensePython2e/) | 🆓 🇧🇷 |
| **L13** | Curso Intensivo de Python | Eric Matthes | Novatec | 🇧🇷 |
| **L14** | Automatize Tarefas Maçantes com Python | Al Sweigart | Novatec · [versão em inglês gratuita](https://automatetheboringstuff.com) | 🇧🇷 |
| **L15** | Lógica de Programação: A Construção de Algoritmos e Estruturas de Dados | André Forbellone e Henri Eberspächer | Pearson | 🇧🇷 🎓 |
| **L16** | Pro Git | Scott Chacon e Ben Straub | [git-scm.com/book/pt-br/v2](https://git-scm.com/book/pt-br/v2) | 🆓 🇧🇷 |
| **L17** | GitHub Docs – Primeiros passos | GitHub | [docs.github.com/pt/get-started](https://docs.github.com/pt/get-started) | 🆓 🇧🇷 |
| **L18** | O Programador Pragmático | David Thomas e Andrew Hunt | Bookman | 🇧🇷 🎓 |
| **L19** | Código Limpo | Robert C. Martin | Alta Books | 🇧🇷 🎓 |
| **L20** | C Completo e Total | Herbert Schildt | Makron Books / Pearson | 🇧🇷 🎓 |

---

## 2. Aulas e livros

| Aula | Livros | O que usar |
|------|--------|------------|
| **Todas** (estante da equipe) | **L01**, **L02**, **L03** | **L01** dá a visão geral de quase tudo o que o curso aborda e ajuda o instrutor a montar a ordem das explicações. **L02** e **L03** são fonte de analogias para quem nunca programou. |
| [**01** – Hardware e Software](aula-01-hardware-e-software/) | **L02**, **L04**, **L05**, **L20** | **L02** segue a mesma linha da aula: binário, ASCII, portas lógicas e como a CPU soma. **L04** aprofunda CPU e memória, e **L05**, o sistema operacional (para a equipe). **L20** mostra a linguagem C, que fica perto do hardware (memória, ponteiros, tipos de dados em bits), e complementa o vídeo "Como o computador soma? Da Linguagem C ao transistor" dos links úteis. |
| [**02** – Redes e Internet](aula-02-redes-e-internet/) | **L06**, **L07**, **L08** | **L06** começa pelas aplicações (HTTP, DNS) e desce até as camadas mais baixas, na mesma direção da aula. **L07** é a referência de HTML, CSS e JavaScript. **L08** é para os alunos que quiserem ir além da primeira página HTML. |
| [**03** – Pensamento Computacional](aula-03-pensamento-computacional-e-linguagens/) | **L09**, **L03**, **L10**, **L20** | No **L09**, o capítulo de pesquisa binária é o exemplo da lista telefônica ("página por página × dividir para conquistar"). **L10** traz atividades sem computador (binário, busca, ordenação) para usar em sala. **L20** ajuda a comparar linguagens: as mesmas variáveis, `if` e laços em C, uma linguagem compilada, e em Python, uma linguagem interpretada. |
| [**04** – Exercícios para casa](aula-04-exercicios-casa/) | **L11**, **L12** | Primeiros capítulos (variáveis, entrada e saída, `if`) para os alunos consultarem enquanto explicam os programas. |
| [**05** – Lógica de Programação II](aula-05-logica-de-programacao-ii/) | **L11**, **L12**, **L15** | **L11** segue a mesma ordem do curso: `if`/`elif`/`else` → `while` → `for`. **L15** é fonte de exercícios de lógica, independente de linguagem. |
| [**06** – Funções](aula-06-funcoes/) | **L12**, **L11**, **L13**, **L14**, **L18** | **L12** é ótimo nos capítulos de funções. **L13** e **L14** trazem projetos (incluindo um jogo, como a Arena de dados). Para a equipe, o princípio DRY ("não se repita") do **L18** é a motivação da aula. |
| [**07** – Git e GitHub](aula-07-git-e-github/) | **L16**, **L17** | Os capítulos 1 a 3 do **L16** (primeiros passos, comandos básicos e branches) cobrem toda a aula. **L17** explica como criar a conta, o repositório e o *Profile README*. Complemento: o [manual de criação de conta](aula-07-git-e-github/material-de-apoio/como-criar-conta-no-github.md). |
| **Equipe** (boas práticas) | **L18**, **L19**, **L20** | Não são conteúdo das aulas, mas ajudam a ensinar boas práticas desde cedo. **L19** é útil para revisar os códigos dos exercícios (nomes claros, funções pequenas). **L20** é a referência para quem quiser entender o que acontece "por baixo" do Python, como memória e tipos. |
