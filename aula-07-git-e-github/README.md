# Aula 07 – Versionamento de Código: Git & GitHub

**Do primeiro commit ao perfil profissional**: como guardar o histórico do seu código, trabalhar
sem medo de estragar o projeto e mostrar o seu trabalho para o mundo.

🎥 **Gravação:** _(adicionar link da gravação)_

## Objetivos

- Entender o que é versionamento: uma "máquina do tempo" para o projeto
- Saber a diferença entre **Git** (ferramenta, no seu computador) e **GitHub** (plataforma, na internet)
- Entender o que é um repositório local e um repositório remoto (`push` e `pull`)
- Conhecer o fluxo de trabalho: diretório de trabalho → `git add` → `git commit` → `git push`
- Usar branches para testar alterações sem quebrar o projeto principal
- Criar um perfil profissional no GitHub com o *Profile README*

## Material

| Tipo | Arquivo |
|------|---------|
| Slides | [070-Dominando-Git-e-GitHub.pdf](slides/070-Dominando-Git-e-GitHub.pdf) |
| Manual | [Como criar uma conta no GitHub](material-de-apoio/como-criar-conta-no-github.md) |

## Comandos úteis (cheat sheet)

| Comando | O que faz |
|---------|-----------|
| `git init` | Inicializa um novo repositório local |
| `git clone URL` | Copia um repositório remoto para o computador |
| `git status` | Mostra a situação atual dos arquivos |
| `git add .` | Prepara todas as alterações para o commit (vai para a *staging area*) |
| `git commit -m "mensagem"` | Registra a alteração na linha do tempo |
| `git push` | Envia as alterações para o GitHub |
| `git pull` | Busca as atualizações que estão no GitHub |
| `git log` | Mostra o histórico de commits |
| `git branch` | Lista as branches (ramificações) |
| `git switch nome` | Troca de branch |
| `git diff` | Mostra as diferenças exatas no código |

## Exercícios

1. [Primeiro commit](exercicios/01-primeiro-commit/): a missão prática da aula. Crie a sua conta
   no GitHub, o repositório do *Profile README* e faça o seu primeiro commit e push

## Revisão rápida

1. Qual comando prepara os arquivos para o commit?
2. Qual comando salva a "foto" do projeto na história?
3. Para que serve criar uma branch?
4. Como envio o meu código para a nuvem?

<details>
<summary>Respostas</summary>

1. `git add` (por exemplo, `git add .` prepara todos os arquivos alterados).
2. `git commit -m "mensagem"`: registra um ponto na linha do tempo, com uma mensagem explicando o que mudou.
3. Para criar um "universo paralelo" onde você testa alterações sem quebrar o projeto principal (`main`).
   Quando estiver tudo certo, você junta as alterações de volta com um *merge*.
4. Com `git push`, que envia os commits do repositório local para o repositório remoto no GitHub.

</details>
