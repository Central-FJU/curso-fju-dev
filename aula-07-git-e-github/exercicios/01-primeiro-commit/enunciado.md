# Primeiro commit

## A missão

Criar o seu **perfil profissional no GitHub** e fazer o seu primeiro commit e push.

O GitHub tem um "truque": se você criar um repositório **público** com o **mesmo nome do seu
usuário**, o arquivo `README.md` desse repositório aparece como a página inicial do seu perfil.

> Exemplo: o usuário `maria-dev` cria o repositório `maria-dev/maria-dev` com um `README.md`.

## Passo a passo

1. Crie a sua conta no [GitHub](https://github.com) seguindo o
   [manual "Como criar uma conta no GitHub"](../../material-de-apoio/como-criar-conta-no-github.md).
   **Dica:** escolha um nome de usuário profissional. Evite apelidos: ele faz parte do seu currículo.
2. Crie o repositório "secreto": um repositório **público** com o mesmo nome do seu usuário
   (`seu-usuario/seu-usuario`).
3. Adicione um arquivo `README.md` com:
   - uma apresentação (quem é você);
   - as tecnologias que está aprendendo (por exemplo, Python);
   - os seus projetos (pode colocar os exercícios do curso);
   - como entrar em contato (use um contato profissional, nunca dados pessoais como telefone ou endereço).
4. Faça o seu primeiro **commit** e **push**: clone o repositório no seu computador, altere o
   `README.md` e envie a alteração para o GitHub usando os comandos da aula.

## Para conferir

- Abra `https://github.com/seu-usuario`: o seu README deve aparecer no topo do perfil.
- Rode `git log` no seu computador: o seu commit deve aparecer no histórico.

## Desafio extra

Crie uma branch chamada `teste`, faça uma alteração no README, faça o commit nela e volte para a
`main` com `git switch main`. O que aconteceu com a alteração? Ela some da `main`?
