
Aplicação web MVP construída com Python (Flask), HTML5, CSS3 e JavaScript para o gerenciamento de doações de uma ONG. Conta com interface responsiva, modo escuro, controles de acessibilidade de fonte e persistência de dados em arquivo JSON.

---

# 💙 Instituto Mãos Solidárias

### Sistema de Gestão Social — MVP

O **Instituto Mãos Solidárias** é um projeto desenvolvido como um Produto Mínimo Viável (MVP), com o objetivo de facilitar o gerenciamento de doações por meio de uma aplicação web simples, intuitiva e acessível.

O sistema foi desenvolvido utilizando **Python, Flask, HTML, CSS e JavaScript**, com armazenamento de informações em arquivos JSON.

---

## 📂 Estrutura do projeto

O projeto está organizado da seguinte maneira:

```text
instituto-maos-solidarias/
│
├── app.py
├── doacoes.json
│
└── templates/
    └── index.html
```

### ⚙️ Função de cada arquivo

**`app.py` — Arquivo principal**

Responsável pelo funcionamento da aplicação. Suas principais funções são:

- Inicializar o servidor Flask.
- Criar e gerenciar as rotas da aplicação.
- Receber e processar requisições dos usuários.
- Cadastrar, consultar e gerenciar informações das doações.
- Conectar o back-end com as páginas HTML.

**`doacoes.json` — Armazenamento de dados**

Funciona como uma estrutura simples de armazenamento de informações, utilizada como alternativa inicial a bancos de dados tradicionais, como SQLite e PostgreSQL.

Exemplo de estrutura:

```json
[
    {
        "nome": "João",
        "valor": 100
    }
]
```

**`templates/` — Diretório de páginas HTML**

Pasta utilizada pelo Flask para armazenar os arquivos responsáveis pela interface da aplicação.

**`index.html` — Interface do usuário**

Responsável pela apresentação visual do sistema, contendo elementos como:

- Formulários para cadastro de doações.
- Botões e elementos de interação.
- Estrutura e organização das páginas.
- Integração com arquivos CSS e JavaScript.

---

## 🚀 Funcionalidades implementadas

O MVP conta com as seguintes funcionalidades:

- ✅ Gerenciamento e cadastro de doações.
- ✅ Interface responsiva.
- ✅ Modo escuro (Dark Mode).
- ✅ Controle de acessibilidade do tamanho da fonte.
- ✅ Persistência de dados utilizando JSON.
- ✅ Aplicação web desenvolvida com Flask.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal do projeto. |
| Flask | Desenvolvimento do servidor e gerenciamento de rotas. |
| HTML5 | Estrutura das páginas. |
| CSS3 | Estilização e responsividade. |
| JavaScript | Interatividade e funcionalidades da interface. |
| JSON | Armazenamento e persistência dos dados. |

---

## 📚 Conhecimentos aplicados

Durante o desenvolvimento deste projeto, foram trabalhados conceitos importantes de desenvolvimento web e integração entre front-end e back-end, incluindo:

- Desenvolvimento de aplicações utilizando Flask.
- Criação e gerenciamento de rotas.
- Manipulação e persistência de dados em arquivos JSON.
- Integração entre Python e HTML.
- Desenvolvimento de interfaces responsivas.
- Implementação de modo escuro.
- Recursos de acessibilidade digital.
- Organização e estruturação de projetos.

---


## 🎯 Objetivo do projeto

O projeto foi desenvolvido com o propósito de validar uma solução tecnológica voltada à gestão social, permitindo o gerenciamento de doações de maneira simples e organizada.

A proposta de utilizar Flask e arquivos JSON possibilitou a construção de um MVP funcional, reduzindo a complexidade inicial do desenvolvimento e permitindo que futuras melhorias sejam implementadas conforme as necessidades do projeto.

---
