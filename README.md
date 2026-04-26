# RastreioFácil

Sistema web de rastreamento de encomendas desenvolvido com Django, com area publica para consulta por codigo e area autenticada para gerenciamento de encomendas e movimentacoes.

## Funcionalidades

- Cadastro e autenticacao de usuarios (login/logout com `django.contrib.auth`)
- Cadastro de encomendas com status atual
- Consulta de rastreio por codigo
- Historico de movimentacoes em formato de timeline
- Dashboard para usuarios logados
- Mensagens de sucesso/erro para feedback de acoes
- Interface moderna com Bootstrap 5

## Requisitos

- Python 3.11+ (recomendado)
- pip

## Instalacao

```bash
python -m venv .venv
```

Ative o ambiente virtual:

- Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

- Linux/macOS:

```bash
source .venv/bin/activate
```

Instale as dependencias:

```bash
pip install django
```

## Como rodar o projeto

Execute os comandos abaixo na raiz do projeto:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Depois acesse [http://127.0.0.1:8000](http://127.0.0.1:8000).

## Criar superusuario

```bash
python manage.py createsuperuser
```

Com o superusuario criado:

- Painel administrativo: [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)
- Dashboard do sistema: [http://127.0.0.1:8000/dashboard](http://127.0.0.1:8000/dashboard)

## Estrutura principal

- `rastreiofacil/`: configuracoes do projeto Django
- `rastreio/`: app principal (models, views, forms, urls)
- `templates/`: templates Bootstrap (`base`, `home`, `resultado`, `dashboard`, `login`, etc.)
