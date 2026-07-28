# Gerenciador de Tarefas — Django clássico (estudo)

Aplicação Django "puro" (sem DRF): páginas HTML renderizadas pelo servidor, login por
sessão e proteção CSRF. Serve de laboratório para depois evoluir pra uma API com DRF.

## Instalar

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Migrar o banco

```bash
python manage.py makemigrations
python manage.py migrate
```

## Criar superuser (acesso ao /admin)

```bash
python manage.py createsuperuser
```

## Rodar

```bash
python manage.py runserver
```

Abra `http://127.0.0.1:8000`.

> Já existe um superuser de estudo criado neste ambiente: usuário `admin`, senha `admin1234`
> (só para uso local — troque ou apague se for versionar/compartilhar o projeto).

## URLs

| URL                        | View                | Descrição                                   |
|-----------------------------|----------------------|----------------------------------------------|
| `/`                         | `lista_tarefas`      | Lista as tarefas do usuário logado           |
| `/tarefas/nova/`            | `criar_tarefa`       | GET: formulário / POST: cria tarefa          |
| `/tarefas/<id>/editar/`     | `editar_tarefa`      | GET: formulário preenchido / POST: salva     |
| `/tarefas/<id>/deletar/`    | `deletar_tarefa`     | POST: apaga a tarefa                         |
| `/tarefas/<id>/toggle/`     | `toggle_concluida`   | POST (AJAX): alterna `concluida` — JSON no sucesso, HTML no erro |
| `/cadastro/`                | `cadastro`           | Cria um novo usuário                         |
| `/login/`                   | `LoginView`          | Login por sessão                             |
| `/logout/`                  | `LogoutView`         | Logout                                       |
| `/admin/`                   | admin nativo         | Gerencia usuários e tarefas                  |

## Estudo

Veja `GUIA_ESTUDO_DJANGO.md` na raiz do repositório para o roteiro de estudo completo,
explicando cada peça (model, view, template, urls, auth por sessão, CSRF) e o caminho
para depois converter isso numa API limpa com Django REST Framework.
