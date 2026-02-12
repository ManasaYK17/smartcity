# SmartCity Backend

This is a scaffold Django REST backend for the Smart City civic complaint system.

Quick start (development):

1. Create a Python venv and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Configure database in `.env` (POSTGRES_*) and set `DJANGO_SECRET`.
3. Run migrations and create superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

4. Run server:

```bash
python manage.py runserver
```

Notes:
- JWT auth endpoints at `/api/auth/token/` etc.
- Complaints API at `/api/complaints/`.
- AI violence endpoint at `/api/ai/violence-detect/`.
- This scaffold includes placeholder AI stubs under `ai_processing/`.
- Update `settings.py` for production readiness.
