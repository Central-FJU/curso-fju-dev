# Como criar uma conta no GitHub

Manual passo a passo para criar a sua conta gratuita no GitHub e deixá-la pronta para o curso.

> ⏱️ Tempo: uns 10 minutos.
> 📋 Você vai precisar de um **e-mail** que você consiga abrir agora (o GitHub manda um código para ele)
> e do **celular** (para a verificação em duas etapas).
> 🎂 É preciso ter **13 anos ou mais** para criar uma conta.

---

## Antes de começar: escolha um bom nome de usuário

O nome de usuário (*username*) aparece no endereço do seu perfil: `https://github.com/seu-usuario`.
Ele faz parte do seu **currículo** de desenvolvedor, então capriche:

| ✅ Bom | ❌ Evite |
|--------|---------|
| `maria-silva`, `msilva-dev`, `joaopedro-souza` | `xXgamerXx`, `princesinha2009`, `naoseiprogramar` |

Dicas:

- Use o seu nome (ou uma variação dele) para as pessoas te encontrarem.
- Pode usar letras, números e hífen (`-`). Não pode usar espaço, acento nem começar com hífen.
- Evite colocar o ano de nascimento ou outros dados pessoais no nome.
- Dá para trocar depois, mas os links antigos param de funcionar. Melhor acertar de primeira.

---

## Passo 1 – Abrir a página de cadastro

1. Acesse [https://github.com](https://github.com).
2. Clique em **Sign up** (Cadastrar), no canto superior direito.

> O site do GitHub é em inglês. Abaixo de cada passo está a tradução do que aparece na tela.

## Passo 2 – Preencher os dados

O GitHub pede, um de cada vez:

| Campo na tela | O que colocar |
|---------------|---------------|
| **Email** | Um e-mail que você usa e consegue abrir agora. |
| **Password** (senha) | Uma senha forte: pelo menos 15 caracteres, **ou** 8 caracteres com letra minúscula e número. Não repita a senha de outros sites. |
| **Username** (nome de usuário) | O nome que você escolheu acima. Se já existir, o GitHub avisa e sugere outros. |
| **Your Country/Region** (país) | Brazil. |
| **Email preferences** | Marque só se quiser receber novidades do GitHub por e-mail (é opcional). |

Clique em **Continue** (Continuar) a cada etapa e, no fim, em **Create account** (Criar conta).

> 🔐 **Senha é segredo.** Não anote em papel deixado no computador da sala, não mande por WhatsApp e
> não conte para ninguém, nem para o professor. Se quiser ajuda para guardar senhas, use um
> gerenciador de senhas.

## Passo 3 – Provar que você não é um robô

O GitHub mostra um pequeno desafio (um quebra-cabeça com imagens, por exemplo).
Clique em **Verify** (Verificar) e siga as instruções da tela.

## Passo 4 – Confirmar o e-mail

1. Abra a sua caixa de entrada. Chegou um e-mail do GitHub com um **código de 8 dígitos**
   (*launch code*).
2. Digite o código na tela do GitHub.

> Não chegou? Espere 1 ou 2 minutos e olhe a pasta **Spam** / **Lixo eletrônico**.
> Se precisar, clique em **Resend the code** (Reenviar o código).

## Passo 5 – Entrar na conta

Depois de confirmar o e-mail, o GitHub pede para você entrar (**Sign in**) com o seu usuário (ou e-mail)
e a senha.

Na primeira vez, ele pode fazer algumas perguntas sobre você (quantas pessoas no time, o que você quer
fazer etc.). Pode responder ou clicar em **Skip** (Pular). Se aparecer a escolha de plano, escolha o
**Free** (gratuito): ele tem tudo o que vamos usar no curso.

🎉 Pronto, a conta está criada! Mas faltam dois ajustes importantes.

---

## Passo 6 – Deixar o seu e-mail privado (recomendado)

Cada commit que você faz guarda um e-mail. Para o seu e-mail pessoal **não aparecer publicamente**
nos seus projetos:

1. Clique na sua foto (canto superior direito) → **Settings** (Configurações).
2. No menu da esquerda, clique em **Emails**.
3. Marque **Keep my email addresses private** (Manter meus e-mails privados).
4. Logo abaixo, o GitHub mostra um e-mail especial no formato
   `números+seu-usuario@users.noreply.github.com`. **Copie e guarde esse e-mail**: ele será usado no
   `git config` (veja o [exercício "Primeiro commit"](../exercicios/01-primeiro-commit/solucao/passo-a-passo.md)).
5. (Opcional) Marque também **Block command line pushes that expose my email**, para o GitHub
   bloquear um envio que mostraria o seu e-mail pessoal por engano.

## Passo 7 – Ativar a verificação em duas etapas (2FA)

A verificação em duas etapas protege a sua conta: mesmo que alguém descubra a sua senha, ainda vai
precisar de um código do **seu** celular. O GitHub exige isso de quem publica código, então ele vai
pedir para você ativar (pode ser na hora ou alguns dias depois).

1. Instale no celular um app autenticador, por exemplo **Google Authenticator** ou
   **Microsoft Authenticator** (gratuitos, na loja do celular).
2. No GitHub: foto → **Settings** → **Password and authentication** (Senha e autenticação).
3. Clique em **Enable two-factor authentication** (Ativar a verificação em duas etapas).
4. Escolha **Authenticator app** e aponte a câmera do app para o QR Code que aparece na tela.
5. Digite o código de 6 dígitos que o app mostra.
6. **Guarde os códigos de recuperação** (*recovery codes*): clique em **Download** e salve o
   arquivo em um lugar seguro. Eles são a única forma de entrar na conta se você perder o celular.

> ⚠️ Os códigos de recuperação valem como senha: não compartilhe nem publique esse arquivo.

---

## Passo 8 – Deixar o perfil com cara profissional (opcional, mas vale a pena)

Clique na sua foto → **Your profile** (Seu perfil) → **Edit profile** (Editar perfil):

- **Name:** o seu nome.
- **Bio:** uma frase curta, por exemplo: *"Estudante de programação no curso FJU Dev. Aprendendo Python."*
- **Foto:** uma foto sua, com boa iluminação, ou um avatar neutro.
- **Links:** se quiser, o seu LinkedIn.

> 🛡️ **Cuidado com dados pessoais.** O perfil é público: qualquer pessoa na internet vê.
> **Não coloque** telefone, endereço, CPF, data de nascimento nem o nome da sua escola.

Depois disso, siga para o [exercício "Primeiro commit"](../exercicios/01-primeiro-commit/) e crie o seu
*Profile README*.

---

## Checklist final

- [ ] Conta criada com um nome de usuário profissional
- [ ] E-mail confirmado
- [ ] E-mail configurado como privado (e o e-mail `@users.noreply.github.com` guardado)
- [ ] Verificação em duas etapas (2FA) ativada e códigos de recuperação guardados
- [ ] Perfil com nome e bio (sem dados pessoais)

## Problemas comuns

| Problema | Solução |
|----------|---------|
| "Username is not available" | Esse nome já existe. Tente uma variação: `maria-silva-dev`, `msilva`, etc. |
| O código não chegou no e-mail | Olhe a pasta Spam, confira se o e-mail foi digitado certo e peça para reenviar. |
| Esqueci a senha | Na tela de **Sign in**, clique em **Forgot password?** e siga as instruções enviadas por e-mail. |
| Perdi o celular com o app autenticador | Use um dos **códigos de recuperação** para entrar e depois configure o 2FA de novo. |
