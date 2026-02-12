# Backend (Django) — Views, Routes, Permissions

## Customer Pages
All customer pages require login (Google via Allauth).

### Routes
- `/` → redirect to `/dashboard/`
- `/dashboard/` → today's timeline + quick add buttons
- `/log/<date>/` → day view timeline for a selected date
- `/add/bottle/` → add bottle feed
- `/add/breast/` → add breastfeed
- `/add/nap/` → add nap
- `/add/night/` → add night sleep (bedtime + asleep times)
- `/night/<night_id>/waking/add/` → add waking cycle to night
- `/edit/<type>/<id>/` → edit entry
- `/delete/<type>/<id>/` → delete entry
- `/children/` → manage child profile(s) (keep simple in v1)

### Ownership Rules
For all event types:
- The logged-in user can only CRUD their own entries (`entry.user_id == request.user.id`)

## Admin Center
Two admin layers:

### 1) Django Admin (built-in)
- `/admin/`
- Admins (staff/superuser) can view/edit all customers and logs
- Use search + filters
- Good enough for v1 monitoring

### 2) Optional: Custom Admin Dashboard (nice UX)
- `/admin-dashboard/`
- Table of customers
- Clicking customer opens chronological view by date range

## Timeline / Chronological Log
We will build a "timeline aggregator" in Python that:
- Pulls all events for a day for a child:
  - BottleFeed, BreastFeed, Nap, NightSleep, NightWaking (joined to NightSleep)
- Converts each row into a unified `TimelineItem` with:
  - `timestamp`
  - `type` (bottle, breast, nap, night, waking)
  - `summary`
  - `details`
  - `notes`
- Sort by `timestamp` ascending

Night sleep will display:
- Put in bed
- Fell asleep
- Waking cycles (awake -> back asleep)
- Final wake
- Out of bed
All in one chronological flow.

## Validation Rules
- Datetimes must be reasonable (allow partial entries; many fields optional until known)
- For night wakings:
  - awake_at required
  - back_asleep_at optional (can be added later)
- For bottle feeds:
  - require at least one volume (ml or oz)

