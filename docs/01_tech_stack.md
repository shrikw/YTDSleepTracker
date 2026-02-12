# Tech Stack (Python Front + Back)

## Framework
- **Django** (Python backend + server-rendered frontend)
- **Django Templates** for UI (mobile-first)
- **Django Admin** for admin center

## Authentication
- **Google OAuth** via `django-allauth`
- Customers sign in with Google
- Admins sign in with username/password (Django staff/superuser)

## Database
- **Supabase Postgres** (managed Postgres)
- Django connects using Supabase connection string (DATABASE_URL)
- Tables are created via Django migrations (applied against Supabase DB)

## Styling
- Lightweight CSS using CSS variables (brand colors)
- Responsive mobile-first layout
- Simple, thumb-friendly inputs (large buttons, minimal typing)

## Hosting
- **DigitalOcean** App Platform or Droplet
- Recommended: App Platform for easiest deploy; Droplet for full control
