# 🔐 Sistema de Login e Gerenciamento de Usuários com Flask

Aplicação web desenvolvida em Python com o microframework **Flask** para autenticação de usuários e controle administrativo, utilizando um arquivo JSON para persistência de dados.

## 🚀 Funcionalidades

- **Tela de Login:** Autenticação de usuários comuns e acesso restrito para administrador.
- **Painel do Administrador (`/adm`):**
  - Cadastro de novos usuários.
  - Listagem de usuários registrados.
  - Exclusão de usuários cadastrados.
  - para acessar: nome; adm senha; 4567
- **Feedback Visual:** Alertas dinâmicos (`flash messages`) para login inválido, cadastro e exclusão.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Flask** (Back-end e rotas)
- **HTML5 / Jinja2** (Templates)
- **CSS3** (Estilização)
- **JSON** (Armazenamento de dados)

## 📂 Estrutura do Projeto

```text
├── main.py              # Arquivo principal com as rotas da aplicação
├── usuarios.json        # Banco de dados local em formato JSON
├── requirements.txt     # Dependências do projeto
├── templates/           # Páginas HTML (login, administrator, user)
└── static/              # Arquivos CSS e imagens

# share:
https://simple-login-system-1-yrsu.onrender.com/
