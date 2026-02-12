# Yawn to Dawn Sleep Tracker

A child sleep-tracking web app where parents log in via Google and track daily sleep + feeds,
and admins monitor customer schedules and logs.

## Quick Start (local development)

```bash
# 1. Create & activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy .env.sample → .env and fill in your values
cp .env.sample .env

# 4. Run migrations
python manage.py migrate

# 5. Create a superuser (admin access)
python manage.py createsuperuser

# 6. Run the dev server
python manage.py runserver
```

Visit http://localhost:8000/ for the customer app and http://localhost:8000/admin/ for admin.

## Documentation

All specs live in the `docs/` folder:

| File | Description |
|------|-------------|
| `docs/00_project_overview.md` | Key requirements and visual design |
| `docs/01_tech_stack.md` | Framework, auth, DB, hosting choices |
| `docs/02_database_schema.md` | Django models and field specs |
| `docs/03_backend_views_and_routes.md` | Routes, permissions, timeline logic |
| `docs/04_frontend_mobile_ux.md` | Mobile-first templates and UX rules |
| `docs/05_repo_structure.md` | Recommended directory layout |
| `docs/06_supabase_setup.md` | Supabase Postgres connection guide |
| `docs/07_google_login_allauth.md` | Google OAuth via django-allauth |
| `docs/08_deployment_digitalocean.md` | DigitalOcean deployment options |
| `docs/09_build_tasks_for_cursor.md` | Step-by-step build task list |

## License

Private / proprietary.
