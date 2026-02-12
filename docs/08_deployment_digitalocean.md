# Deployment on DigitalOcean

## Option A (Recommended): DigitalOcean App Platform
- Build from GitHub repo
- Add environment variables:
  - SECRET_KEY
  - DEBUG=false
  - DATABASE_URL (Supabase)
  - ALLOWED_HOSTS
  - GOOGLE_CLIENT_ID
  - GOOGLE_CLIENT_SECRET

- Use Gunicorn:
  - gunicorn ytd.wsgi:application

- Configure static files:
  - collectstatic during build
  - serve via App Platform static component or whitenoise

## Option B: Droplet
- Provision Ubuntu droplet
- Install Python, nginx, certbot
- Run Gunicorn behind nginx
- Use systemd service
- SSL with Let's Encrypt

## Notes
- Supabase remains the DB host, DO is the app host
- Ensure timezone handling (store in UTC, display in local)
