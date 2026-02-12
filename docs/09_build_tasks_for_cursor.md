# Cursor Build Tasks (Step-by-Step)

## Phase 1 — Project Bootstrap
1. Create Django project `ytd`
2. Create apps:
   - `accounts`
   - `tracker`
3. Add dependencies:
   - django
   - django-allauth
   - psycopg (or psycopg2-binary)
   - python-dotenv
   - whitenoise
4. Load env vars from `.env`

## Phase 2 — Models + Migrations
1. Implement models:
   - Child
   - BottleFeed
   - BreastFeed
   - Nap
   - NightSleep
   - NightWaking
2. Add indexes
3. Run migrations against Supabase DB

## Phase 3 — Auth
1. Configure allauth
2. Configure Google provider
3. Customer login flow
4. Create superuser for admin center

## Phase 4 — Customer UI
1. Theme CSS with your colors:
   - bg #f6f6f6
   - cards #e9d0ce
   - highlight #cc787d
2. Add logo to navbar
3. Build pages:
   - dashboard (today)
   - day view
   - add/edit forms for each entry type
   - add waking cycles to a night
4. Notes/comments enabled on every entry

## Phase 5 — Timeline Aggregation
1. Implement timeline service to unify events
2. Sort chronologically
3. Render cards day-by-day

## Phase 6 — Admin Monitoring
1. Use Django admin to view all users + logs
2. Add list filters by date/user/child
3. (Optional) add custom admin dashboard for better viewing

## Phase 7 — Deployment
1. Add Dockerfile (optional but recommended)
2. Deploy to DigitalOcean App Platform
3. Configure env vars + domains + HTTPS
