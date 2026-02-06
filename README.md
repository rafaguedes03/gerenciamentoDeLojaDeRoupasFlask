# gerenciamentoDeLojaDeRoupasFlask
🛍️ Sistema de Gerenciamento de Loja de Roupas – Flask

Este projeto consiste em um sistema web simples para gerenciamento de uma loja de roupas, desenvolvido como trabalho escolar, utilizando o framework Flask (Python).
O sistema permite o controle básico de clientes, produtos e vendas, além de contar com login e logout de usuários.

📌 Funcionalidades
🔐 Autenticação

Login de usuário

Logout para encerramento da sessão

Proteção de rotas (acesso apenas para usuários autenticados)

👤 Clientes

Listagem de clientes

Busca por nome

Cadastro de novos clientes

Exclusão de clientes

📦 Produtos

Listagem de produtos

Busca por nome

Cadastro de produtos

Controle de quantidade e valor unitário

Exclusão de produtos

🧾 Vendas

Registro de vendas

Informações da venda:

Nome do cliente

Valor total

Data automática do dia da compra

Listagem de vendas registradas

🧱 Tecnologias Utilizadas

Python 3

Flask

Flask-Login (autenticação)

Flask-SQLAlchemy (ORM)

SQLite (banco de dados)

HTML + CSS

Docker

Docker Compose

📂 Estrutura do Projeto
loja-flask/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── auth.py
│   ├── templates/
│   └── static/
│       └── style.css
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run.py
└── README.md

🗄️ Banco de Dados

O sistema utiliza SQLite, um banco de dados leve baseado em arquivo.
As tabelas são criadas automaticamente na primeira execução da aplicação, através do SQLAlchemy.

Principais entidades:

User

Cliente

Produto

Venda

🐳 Docker

O projeto utiliza Docker para padronizar o ambiente de execução, garantindo que a aplicação funcione da mesma forma em qualquer computador.

📦 Pré-requisitos

Docker

Docker Compose

▶️ Como executar o projeto

Na pasta raiz do projeto, execute:

docker compose up --build


Após isso, acesse no navegador:

http://localhost:5000

🔑 Usuário de Acesso

Usuário padrão criado manualmente no banco:

Usuário: admin
Senha: 123

🎨 Interface

A interface foi construída com templates HTML e um arquivo CSS próprio, localizado na pasta static, garantindo separação entre lógica e apresentação visual.

🎯 Objetivo Educacional

Este projeto tem como objetivo aplicar conceitos fundamentais de:

Desenvolvimento web com Flask

Organização de código

CRUD com banco de dados

Autenticação de usuários

Uso de containers com Docker

Sendo assim, trata-se de um sistema simples, porém funcional e bem estruturado, adequado para fins acadêmicos.

📌 Observações

O sistema não tem foco em segurança avançada, pois se trata de um projeto educacional.

As senhas são armazenadas de forma simples, apenas para fins didáticos.

👨‍💻 Autor

Projeto desenvolvido como trabalho escolar, utilizando Flask e Docker, com foco em aprendizado prático de desenvolvimento web.