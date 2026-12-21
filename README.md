<h1 align="center">APIs com Django</h1>

<p align="center">Projetos de estudo de back-end com Python e Django</p>

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

## 📦 Projetos

| Projeto | O que tem | Rotas |
|---|---|---|
| **[SGTA](./SGTA)** | Tarefas com título, descrição, status e data de entrega | `GET /api/tarefas/` |
| **[prova](./prova)** | Usuários e tarefas com responsável, com Dockerfile e Docker Compose | `GET /api/usuarios/`<br/>`GET /api/usuarios/<id>/`<br/>`GET /api/tarefas/` |
| **[BJ](./BJ)** | Projeto em desenvolvimento | — |

## ▶️ Como rodar

Requer Python 3.12 ou superior. O banco de dados padrão é o SQLite.

```bash
cd SGTA/backend              # ou prova/backend
python -m venv .venv
source .venv/bin/activate    # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
