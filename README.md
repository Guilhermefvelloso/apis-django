# APIs com Django

Projetos de estudo de back-end com Python e Django.

| Projeto | O que tem | Rotas |
|---|---|---|
| [SGTA](./SGTA) | Sistema de tarefas com título, descrição, status e data de entrega | `/api/tarefas/` |
| [prova](./prova) | Usuários e tarefas com responsável, com Dockerfile e Docker Compose | `/api/usuarios/` · `/api/usuarios/<id>/` · `/api/tarefas/` |
| [BJ](./BJ) | Projeto em desenvolvimento | — |

## Como rodar

Requer Python 3.12 ou superior. Por padrão, o banco de dados é o SQLite.

```bash
cd SGTA/backend        # ou prova/backend
python -m venv .venv
source .venv/bin/activate    # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
