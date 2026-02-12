---
name: yawn-to-dawn-execution
overview: Step-by-step execution plan to build the Yawn to Dawn Sleep Tracker end-to-end (Django + Google login + Supabase Postgres + admin monitoring + mobile-first templates + DigitalOcean deploy), grounded in the existing docs/*.md specs.
todos:
  - id: m1-bootstrap
    content: Bootstrap Django project, deps, env loading, static theme, add root .env.sample
    status: completed
  - id: m2-models
    content: Implement tracker models and admin registration per docs/02_database_schema.md
    status: completed
  - id: m3-supabase
    content: Connect to Supabase Postgres and run migrations per docs/06_supabase_setup.md
    status: completed
  - id: m4-auth
    content: Configure Google login via django-allauth + admin login per docs/07_google_login_allauth.md
    status: completed
  - id: m5-crud
    content: Build customer CRUD views/forms/routes with ownership checks per docs/03_backend_views_and_routes.md
    status: completed
  - id: m6-timeline
    content: Implement timeline aggregator and render dashboard/day view chronologically per docs/03_backend_views_and_routes.md
    status: completed
  - id: m7-ui
    content: Mobile-first templates + styling per docs/04_frontend_mobile_ux.md
    status: completed
  - id: m8-logo-deploy
    content: Copy logo per docs/copy_logo.md and deploy to DigitalOcean per docs/08_deployment_digitalocean.md
    status: completed
isProject: false
---

## System Summary

This project builds **“Yawn to Dawn Sleep Tracker”** as specified in:

- `docs/00_project_overview.md`
- `docs/01_tech_stack.md`
- `docs/02_database_schema.md`
- `docs/03_backend_views_and_routes.md`
- `docs/04_frontend_mobile_ux.md`
- `docs/05_repo_structure.md`
- `docs/06_supabase_setup.md`
- `docs/07_google_login_allauth.md`
- `docs/08_deployment_digitalocean.md`
- `docs/09_build_tasks_for_cursor.md`
- `docs/copy_logo.md`

Key requirements (per `docs/00_project_overview.md` and `docs/04_frontend_mobile_ux.md`):

- **Customer app** (server-rendered Django templates, mobile-first):
- Log types: **Bottle feed**, **Breastfeed**, **Nap**, **Night sleep** (with **multiple wakings**).
- Every log supports **notes/comments**.
- A **chronological**, **day-by-day timeline** (today dashboard and date-specific view).
- **Authentication**:
- Customers sign in via **Google OAuth** using `django-allauth` (per `docs/07_google_login_allauth.md`).
- Admins sign in via **Django admin** at `/admin/` (per `docs/01_tech_stack.md`, `docs/03_backend_views_and_routes.md`).
- **Database**:
- Use **Supabase Postgres**, created/managed via **Django migrations** (per `docs/02_database_schema.md`, `docs/06_supabase_setup.md`).
- **Admin monitoring**:
- Admin can view customers and all logs, and review them chronologically (per `docs/00_project_overview.md`, `docs/03_backend_views_and_routes.md`).

---

## Milestones

### M1 — Bootstrap Django project + repo layout

- **Objective**: Create the Django project skeleton and baseline config per `docs/05_repo_structure.md` and `docs/09_build_tasks_for_cursor.md`.
- **Files to create/modify**:
- `manage.py`
- `requirements.txt`
- `README.md`
- `ytd/` (Django project package)
- `accounts/` (app)
- `tracker/` (app)
- `static/css/theme.css`
- `.env.sample` (repo root; per user-provided content and also matching `docs/env.sample`)
- **Detailed tasks checklist**:
- [ ] Create Django project `ytd` (per `docs/05_repo_structure.md`).
- [ ] Create apps `accounts` and `tracker` (per `docs/09_build_tasks_for_cursor.md`).
- [ ] Add baseline dependencies per `docs/09_build_tasks_for_cursor.md`:
- [ ] `django`
- [ ] `django-allauth`
- [ ] Postgres driver (`psycopg` or `psycopg2-binary`)
- [ ] `python-dotenv`
- [ ] `whitenoise`
- [ ] Add `static/css/theme.css` with CSS variables per `docs/04_frontend_mobile_ux.md`.
- [ ] Add root `.env.sample` using the exact content provided in the user request (note: it matches `docs/env.sample`).
- [ ] Set up settings to read environment variables (per `docs/09_build_tasks_for_cursor.md`).
- **Acceptance criteria**:
- [ ] `python manage.py runserver` starts locally with a basic root route wired.
- [ ] `.env.sample` exists at repo root and matches the specified template.

### M2 — Core models + admin registration

- **Objective**: Implement the database model layer exactly as specified in `docs/02_database_schema.md` and expose it in Django admin per `docs/01_tech_stack.md`.
- **Files to create/modify**:
- `tracker/models.py`
- `tracker/admin.py`
- `tracker/apps.py`
- `ytd/settings.py`
- **Detailed tasks checklist**:
- [ ] Implement models (per `docs/02_database_schema.md`):
- [ ] `Child` (UUID id, FK user, optional name/dob, timestamps)
- [ ] `BottleFeed` (occurred_at, volume_ml/volume_oz with validation, notes, timestamps)
- [ ] `BreastFeed` (started_at, duration_minutes, notes, timestamps)
- [ ] `Nap` (put_in_bed_at, fell_asleep_at, woke_at, out_of_bed_at, notes, timestamps)
- [ ] `NightSleep` (put_in_bed_at, fell_asleep_at, final_wake_at, out_of_bed_at, notes, timestamps)
- [ ] `NightWaking` (FK night_sleep, awake_at, back_asleep_at, notes, timestamps)
- [ ] Add the indexes described in `docs/02_database_schema.md`.
- [ ] Register models in `tracker/admin.py` with list display/search/filter focusing on admin monitoring needs in `docs/00_project_overview.md`.
- **Acceptance criteria**:
- [ ] `python manage.py makemigrations` produces migrations for all `tracker` models.
- [ ] Django admin shows all models and allows creating/editing records.

### M3 — Supabase Postgres connection + migrations plan execution

- **Objective**: Configure Django to connect to Supabase Postgres and apply migrations to create tables in Supabase, per `docs/06_supabase_setup.md`.
- **Files to create/modify**:
- `ytd/settings.py`
- `.env` (developer local, not committed)
- `tracker/migrations/*.py`
- **Detailed tasks checklist**:
- [ ] Create Supabase project and obtain connection string (per `docs/06_supabase_setup.md`).
- [ ] Configure Django DB using `DATABASE_URL` (per `docs/01_tech_stack.md`, `docs/06_supabase_setup.md`).
- [ ] Apply migrations against Supabase (per `docs/06_supabase_setup.md`):
- [ ] `python manage.py migrate`
- [ ] Verify tables in Supabase SQL editor (per `docs/06_supabase_setup.md`).
- [ ] Document that access control is enforced in Django views (not Supabase RLS) per `docs/02_database_schema.md`.
- **Acceptance criteria**:
- [ ] Supabase contains `tracker_*` tables listed in `docs/06_supabase_setup.md`.
- [ ] Local app can create/read rows using Supabase as the DB.

### M4 — Authentication (Google via allauth) + admin login

- **Objective**: Implement customer Google login via `django-allauth` and keep admin login via `/admin/`, per `docs/07_google_login_allauth.md` and `docs/03_backend_views_and_routes.md`.
- **Files to create/modify**:
- `ytd/settings.py`
- `ytd/urls.py`
- `accounts/` app files (e.g. `accounts/apps.py`, `accounts/urls.py`)
- Templates for login/landing (under `accounts/templates/` and/or project templates dir)
- **Detailed tasks checklist**:
- [ ] Install/configure `django-allauth` (per `docs/07_google_login_allauth.md`).
- [ ] Configure Sites framework and callback URL per `docs/07_google_login_allauth.md`.
- [ ] Add routes so unauthenticated users see login page; authenticated users go to `/dashboard/` (per `docs/03_backend_views_and_routes.md`).
- [ ] Ensure customer pages require login (per `docs/03_backend_views_and_routes.md`).
- [ ] Ensure admins authenticate via Django admin at `/admin/` (per `docs/03_backend_views_and_routes.md`).
- **Acceptance criteria**:
- [ ] Clicking “Sign in with Google” completes OAuth and creates/updates a Django user.
- [ ] `/dashboard/` is protected (redirects to login when logged out).
- [ ] `/admin/` is accessible to staff/superusers with username/password.

### M5 — CRUD forms, routes, and ownership enforcement

- **Objective**: Build the core customer routes and forms for all log types with strict ownership checks per `docs/03_backend_views_and_routes.md`.
- **Files to create/modify**:
- `tracker/forms.py`
- `tracker/views.py`
- `tracker/urls.py`
- Templates (per `docs/05_repo_structure.md`):
- `tracker/templates/tracker/dashboard.html`
- `tracker/templates/tracker/day_view.html`
- `tracker/templates/tracker/form_bottle.html`
- `tracker/templates/tracker/form_breast.html`
- `tracker/templates/tracker/form_nap.html`
- `tracker/templates/tracker/form_night.html`
- `tracker/templates/tracker/form_waking.html`
- `ytd/urls.py`
- **Detailed tasks checklist**:
- [ ] Implement routes exactly as in `docs/03_backend_views_and_routes.md`:
- [ ] `/` → redirect to `/dashboard/`
- [ ] `/dashboard/`
- [ ] `/log/<date>/`
- [ ] `/add/bottle/`, `/add/breast/`, `/add/nap/`, `/add/night/`
- [ ] `/night/<night_id>/waking/add/`
- [ ] `/edit/<type>/<id>/`, `/delete/<type>/<id>/`
- [ ] `/children/`
- [ ] Implement forms per `docs/04_frontend_mobile_ux.md` (datetime-local, numeric inputs, notes textarea).
- [ ] Enforce ownership rules per `docs/03_backend_views_and_routes.md`:
- [ ] Only allow CRUD when `entry.user_id == request.user.id`.
- [ ] Minimal child management for v1 (per `/children/` in `docs/03_backend_views_and_routes.md` and multi-child note in `docs/00_project_overview.md`).
- **Acceptance criteria**:
- [ ] Logged-in user can create/edit/delete each log type.
- [ ] User cannot access another user’s records (returns 404/403).
- [ ] Notes/comments are saved and displayed.

### M6 — Timeline aggregation + day-by-day rendering

- **Objective**: Implement the unified, chronological timeline aggregator and wire it to dashboard/day view per `docs/03_backend_views_and_routes.md`.
- **Files to create/modify**:
- `tracker/services/timeline.py` (per `docs/05_repo_structure.md`)
- `tracker/views.py`
- `tracker/templates/tracker/dashboard.html`
- `tracker/templates/tracker/day_view.html`
- **Detailed tasks checklist**:
- [ ] Define a unified `TimelineItem` structure per `docs/03_backend_views_and_routes.md`:
- [ ] `timestamp`
- [ ] `type` (bottle, breast, nap, night, waking)
- [ ] `summary`
- [ ] `details`
- [ ] `notes`
- [ ] Link back to edit/delete targets
- [ ] Query strategy per day:
- [ ] Compute a day window (start/end) and fetch all events for that child within the window.
- [ ] Fetch `NightWaking` joined via `NightSleep` (per `docs/03_backend_views_and_routes.md`).
- [ ] Night sleep rendering rules per `docs/03_backend_views_and_routes.md`:
- [ ] Add timeline items for NightSleep milestones (put in bed, fell asleep, final wake, out of bed).
- [ ] Add timeline items for each waking cycle (awake_at, back_asleep_at).
- [ ] Sort all items by `timestamp` ascending.
- [ ] Render cards per the examples in `docs/04_frontend_mobile_ux.md`.
- **Acceptance criteria**:
- [ ] Dashboard shows today’s timeline chronologically.
- [ ] Day view renders any selected date chronologically.
- [ ] NightSleep + NightWaking appear as interleaved chronological events.

### M7 — Mobile-first UI polish + shared layout

- **Objective**: Implement the mobile-first layout, theme colors, and templates per `docs/04_frontend_mobile_ux.md`.
- **Files to create/modify**:
- `static/css/theme.css`
- Base layout template (project-level templates dir, or within `tracker/templates/`)
- `tracker/templates/tracker/*.html`
- **Detailed tasks checklist**:
- [ ] Implement theme tokens exactly per `docs/04_frontend_mobile_ux.md`:
- [ ] background `#f6f6f6`
- [ ] cards `#e9d0ce`
- [ ] highlight `#cc787d`
- [ ] Build sticky top nav per `docs/04_frontend_mobile_ux.md`:
- [ ] Logo (left)
- [ ] Date selector (center)
- [ ] Account menu (right)
- [ ] Implement “Quick Add” buttons on dashboard per `docs/04_frontend_mobile_ux.md`.
- [ ] Ensure minimum 16px text, clear errors, and touch-friendly buttons per `docs/04_frontend_mobile_ux.md`.
- **Acceptance criteria**:
- [ ] UI matches the described layout and colors on mobile viewport.
- [ ] Adding an entry is quick (large inputs/buttons, minimal typing).

### M8 — Logo integration + DigitalOcean deployment

- **Objective**: Integrate the provided logo and deploy to DigitalOcean with correct env vars and static file handling per `docs/copy_logo.md` and `docs/08_deployment_digitalocean.md`.
- **Files to create/modify**:
- `assets/logo.png`
- `static/img/logo.png`
- Templates referencing `{% static 'img/logo.png' %}` (per `docs/copy_logo.md`)
- `ytd/settings.py` (static + whitenoise)
- `Procfile` or platform start config (if used)
- Optional: `Dockerfile` (not required by docs, but mentioned as optional in `docs/09_build_tasks_for_cursor.md`)
- **Detailed tasks checklist**:
- [ ] Follow `docs/copy_logo.md` exactly:
- [ ] Copy `logo.png` → `assets/logo.png`
- [ ] Copy `logo.png` → `static/img/logo.png`
- [ ] Reference logo in templates: `<img src="{% static 'img/logo.png' %}" ... />`
- [ ] Configure static files strategy:
- [ ] Run `collectstatic` during build.
- [ ] Serve via whitenoise (per `docs/09_build_tasks_for_cursor.md` and DO notes in `docs/08_deployment_digitalocean.md`).
- [ ] Deploy Option A: DigitalOcean App Platform (recommended in `docs/08_deployment_digitalocean.md`):
- [ ] Set env vars: secret key, debug, allowed hosts, database url, google client id/secret.
- [ ] Start command: `gunicorn ytd.wsgi:application` (per `docs/08_deployment_digitalocean.md`).
- [ ] Document Option B: Droplet alternative (per `docs/08_deployment_digitalocean.md`).
- **Acceptance criteria**:
- [ ] Deployed app loads, serves CSS/static logo, and can connect to Supabase.
- [ ] Google login works on the production domain callback URL.

---

## Database & Migrations Plan

Grounding docs: `docs/02_database_schema.md`, `docs/06_supabase_setup.md`.

- **How tables are created on Supabase**:
- Django connects to Supabase Postgres using `DATABASE_URL` (per `docs/06_supabase_setup.md`).
- Running `python manage.py migrate` applies Django migrations and creates tables in Supabase (per `docs/06_supabase_setup.md`).

- **Model list and key fields (must match `docs/02_database_schema.md`)**:
- `Child`: `id (uuid)`, `user (FK)`, `name?`, `date_of_birth?`, timestamps.
- `BottleFeed`: `id (uuid)`, `user (FK)`, `child (FK)`, `occurred_at`, `volume_ml?`, `volume_oz?`, `notes?`, timestamps.
- Rule: one of `volume_ml` or `volume_oz` required.
- `BreastFeed`: `id (uuid)`, `user (FK)`, `child (FK)`, `started_at`, `duration_minutes`, `notes?`, timestamps.
- `Nap`: `id (uuid)`, `user (FK)`, `child (FK)`, `put_in_bed_at`, `fell_asleep_at?`, `woke_at?`, `out_of_bed_at?`, `notes?`, timestamps.
- `NightSleep`: `id (uuid)`, `user (FK)`, `child (FK)`, `put_in_bed_at`, `fell_asleep_at?`, `final_wake_at?`, `out_of_bed_at?`, `notes?`, timestamps.
- `NightWaking`: `id (uuid)`, `night_sleep (FK, related_name="wakings")`, `awake_at`, `back_asleep_at?`, `notes?`, timestamps.

- **Indexes (per `docs/02_database_schema.md`)**:
- Event tables indexed by `(user_id, occurred/start/put_in_bed datetime)`.
- `NightWaking` indexed by `(night_sleep_id, awake_at)`.

---

## Authentication Plan

Grounding docs: `docs/07_google_login_allauth.md`, `docs/03_backend_views_and_routes.md`, `docs/01_tech_stack.md`.

- **Google login with `django-allauth` (customers)**:
- Configure `django-allauth` and Google provider (per `docs/07_google_login_allauth.md`).
- Ensure callback URL matches:
- `https://YOUR_DOMAIN/accounts/google/login/callback/` (per `docs/07_google_login_allauth.md`).
- After OAuth, user is created/updated in Django and used as the foreign key for all logs (per `docs/07_google_login_allauth.md`).

- **Admin login (Django admin)**:
- Use `/admin/` with staff/superuser accounts (per `docs/07_google_login_allauth.md`, `docs/03_backend_views_and_routes.md`).

- **Session/cookie behavior**:
- Use Django sessions (cookie-based session id).
- For production (per typical Django hardening aligned with `docs/08_deployment_digitalocean.md`):
- `DJANGO_DEBUG=false`.
- Set allowed hosts from `DJANGO_ALLOWED_HOSTS`.
- Set CSRF trusted origins from `DJANGO_CSRF_TRUSTED_ORIGINS`.
- Enable secure cookies when HTTPS is active (e.g., `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`).

---

## Timeline Aggregation Plan

Grounding docs: `docs/03_backend_views_and_routes.md`, `docs/04_frontend_mobile_ux.md`, `docs/02_database_schema.md`.

- **Unified timeline data structure** (per `docs/03_backend_views_and_routes.md`):
- `timestamp`: datetime used for global sorting.
- `type`: one of `bottle`, `breast`, `nap`, `night`, `waking`.
- `summary`: short string for the card title.
- `details`: structured data used by templates to render lines like the examples in `docs/04_frontend_mobile_ux.md`.
- `notes`: optional.

- **Query strategy per day**:
- Input: `user`, `child`, and selected day.
- Compute day window boundaries (start/end-of-day).
- Fetch:
- Bottle feeds by `occurred_at` in window.
- Breastfeeds by `started_at` in window.
- Naps by `put_in_bed_at` in window.
- Night sleeps by `put_in_bed_at` in window.
- Night wakings by joining `NightWaking` → `NightSleep` and filtering relevant nights (per `docs/03_backend_views_and_routes.md`).
- Build `TimelineItem`s then sort by `timestamp` ascending.

- **How NightSleep + NightWaking render chronologically** (per `docs/03_backend_views_and_routes.md`):
- Expand one `NightSleep` row into multiple timeline items:
- put_in_bed_at
- fell_asleep_at (if present)
- each waking cycle:
- awake_at
- back_asleep_at (if present)
- final_wake_at (if present)
- out_of_bed_at (if present)
- This creates a single chronological list interleaving with other event types.

---

## UI Implementation Plan

Grounding docs: `docs/04_frontend_mobile_ux.md`, `docs/05_repo_structure.md`, `docs/00_project_overview.md`.

- **Mobile-first layout rules** (per `docs/04_frontend_mobile_ux.md`):
- Large touch targets, minimal typing.
- Use `datetime-local` for time fields, numeric inputs for volume/duration.
- Show clear error messages; avoid tiny text (min 16px).

- **Color usage (exact)** (per `docs/04_frontend_mobile_ux.md` and `docs/00_project_overview.md`):
- Background: `#f6f6f6`
- Cards: `#e9d0ce`
- Accents/highlight: `#cc787d`

- **Templates needed (and what each contains)** (per `docs/05_repo_structure.md` and `docs/04_frontend_mobile_ux.md`):
- `tracker/templates/tracker/dashboard.html`:
- Sticky top nav with logo/date/account.
- “Quick Add” buttons (Bottle/Breast/Nap/Night).
- Chronological timeline cards.
- `tracker/templates/tracker/day_view.html`:
- Date selector and full-day chronological timeline.
- `tracker/templates/tracker/form_bottle.html`:
- Timing + volume (ml/oz toggle) + notes.
- `tracker/templates/tracker/form_breast.html`:
- Start time + duration + notes.
- `tracker/templates/tracker/form_nap.html`:
- Put in bed + optional asleep/awake/out + notes.
- `tracker/templates/tracker/form_night.html`:
- Put in bed + optional asleep/final wake/out + notes + “Add waking” flow.
- `tracker/templates/tracker/form_waking.html`:
- Awake at + optional back asleep + notes.

---

## Logo Integration

Grounding doc: `docs/copy_logo.md`.

- Follow `docs/copy_logo.md` exactly:
- Copy `logo.png` (repo root) → `assets/logo.png`.
- Copy `logo.png` (repo root) → `static/img/logo.png`.
- Reference in templates using Django static:
- `<img src="{% static 'img/logo.png' %}" ... />`

---

## Deployment Plan (DigitalOcean)

Grounding doc: `docs/08_deployment_digitalocean.md`.

- **Option A: App Platform (recommended)**:
- Configure build to run migrations and `collectstatic`.
- Start command: `gunicorn ytd.wsgi:application`.
- Set environment variables (align with root `.env.sample`):
- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG=false`
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CSRF_TRUSTED_ORIGINS`
- `DATABASE_URL` (Supabase)
- `GOOGLE_CLIENT_ID`
- `GOOGLE_CLIENT_SECRET`
- `APP_BASE_URL` (production base URL)
- `WHITENOISE_ENABLED=true`

- **Option B: Droplet alternative**:
- Provision Ubuntu, run Gunicorn behind nginx, SSL via Let’s Encrypt (per `docs/08_deployment_digitalocean.md`).

- **Static file strategy**:
- `collectstatic` + whitenoise (mentioned in `docs/09_build_tasks_for_cursor.md` and DO notes in `docs/08_deployment_digitalocean.md`).

---

## Definition of Done

- [ ] Google login works end-to-end (per `docs/07_google_login_allauth.md`).
- [ ] Admin login works via `/admin/` and admin can view customers + all logs (per `docs/03_backend_views_and_routes.md`).
- [ ] Supabase Postgres is the live DB and tables are created via Django migrations (per `docs/06_supabase_setup.md`).
- [ ] Customer can create/edit/delete:
- [ ] Bottle feed
- [ ] Breastfeed
- [ ] Nap
- [ ] Night sleep
- [ ] Multiple night wakings
- [ ] Notes/comments appear everywhere they’re supported (per `docs/00_project_overview.md`).
- [ ] Chronological day-by-day timeline renders correctly (per `docs/03_backend_views_and_routes.md`).
- [ ] Mobile-first UI matches theme and layout (per `docs/04_frontend_mobile_ux.md`).
- [ ] Deployed to DigitalOcean with static files and DB connectivity (per `docs/08_deployment_digitalocean.md`).

---

## Smoke Test Checklist

- [ ] **Login works**:
- [ ] Customer can sign in with Google.
- [ ] Admin can sign in at `/admin/`.
- [ ] **Create each log type works**:
- [ ] Bottle feed create/edit/delete.
- [ ] Breastfeed create/edit/delete.
- [ ] Nap create/edit/delete.
- [ ] Night sleep create/edit/delete.
- [ ] Add multiple night wakings to a night.
- [ ] **Notes appear**:
- [ ] Notes saved and displayed for each log type.
- [ ] **Chronological timeline**:
- [ ] Dashboard shows today’s items sorted by time.
- [ ] Day view shows selected date sorted by time.
- [ ] NightSleep + NightWaking events interleave chronologically as specified in `docs/03_backend_views_and_routes.md`.
- [ ] **Admin monitoring**:
- [ ] Admin can view all customers and logs in Django admin.