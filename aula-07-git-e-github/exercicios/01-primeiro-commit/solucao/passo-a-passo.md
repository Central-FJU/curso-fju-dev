# Primeiro commit – solução comentada

Nos exemplos, troque `seu-usuario` pelo seu nome de usuário do GitHub.

## 1. Configurar o Git (só na primeira vez)

O Git precisa saber quem está fazendo os commits:

```bash
git config --global user.name "Seu Nome"
git config --global user.email "numeros+seu-usuario@users.noreply.github.com"
```

Use o e-mail privado `@users.noreply.github.com` que aparece em **Settings → Emails** (veja o passo 6
do [manual de criação de conta](../../../material-de-apoio/como-criar-conta-no-github.md)). Assim o seu
e-mail pessoal não fica público nos commits.

## 2. Criar o repositório no GitHub

No GitHub, clique em **New repository**:

- **Repository name:** `seu-usuario` (igual ao seu nome de usuário). O GitHub mostra um aviso
  dizendo que esse é um repositório especial.
- Marque **Public**.
- Marque **Add a README file**.
- Clique em **Create repository**.

## 3. Clonar o repositório no computador

```bash
git clone https://github.com/seu-usuario/seu-usuario.git
cd seu-usuario
```

`git clone` copia o repositório remoto (GitHub) para uma pasta no seu computador (repositório local).

## 4. Editar o README.md

Abra o `README.md` no editor (ex.: VS Code) e escreva algo como:

```markdown
# Olá, eu sou a Maria! 👋

Estou aprendendo programação no curso FJU Dev.

## 💻 Tecnologias
- Python
- Git e GitHub

## 🚀 Projetos
- Arena de dados (jogo em Python)

## 📫 Contato
- LinkedIn: linkedin.com/in/seu-perfil
```

## 5. Commit e push

```bash
git status                                   # o README.md aparece como modificado
git add .                                    # prepara o arquivo (staging area)
git commit -m "Adiciona apresentação no README"   # salva a "foto" na história
git push                                     # envia para o GitHub
```

Na primeira vez, o Git pode pedir para você entrar na sua conta do GitHub pelo navegador.

## 6. Conferir

```bash
git log
```

O seu commit aparece no topo do histórico. Depois abra `https://github.com/seu-usuario`: o README
aparece na página do seu perfil.

## Desafio extra: branch

```bash
git switch -c teste           # cria a branch "teste" e já entra nela
# ... altere o README.md ...
git add .
git commit -m "Testa alteração na branch"
git switch main               # volta para a main
```

Ao voltar para a `main`, a alteração **some** do arquivo: ela existe só na branch `teste`.
Esse é o "universo paralelo". Para trazer a alteração para a `main`:

```bash
git merge teste
```
