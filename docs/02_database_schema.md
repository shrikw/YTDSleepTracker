# Database Schema (Supabase Postgres)

We will create tables in Supabase by running Django migrations against the Supabase Postgres database.

## Entities
- User (Django `auth_user`)
- Child (each user can have 1+ children; UI can default to single child if desired)
- BottleFeed
- BreastFeed
- Nap
- NightSleep
- NightWaking (many per NightSleep)

## Why this design?
- Each event table matches your input fields exactly (simple forms, simple validation)
- Night wakings are normalized (unlimited wake cycles)
- Easy to render a chronological timeline by combining events by date/time

---

## Django Models (Field-Level Spec)

### Child
- id (uuid)
- user (FK -> auth_user)
- name (string, optional)
- date_of_birth (date, optional)
- created_at, updated_at

### BottleFeed
- id (uuid)
- user (FK)
- child (FK)
- occurred_at (datetime)  ✅ timing
- volume_ml (decimal, nullable)
- volume_oz (decimal, nullable)
- notes (text, nullable)
- created_at, updated_at

Rules:
- One of `volume_ml` or `volume_oz` must be provided.

### BreastFeed
- id (uuid)
- user (FK)
- child (FK)
- started_at (datetime) ✅ timing
- duration_minutes (int) ✅ duration
- notes (text, nullable)
- created_at, updated_at

### Nap
- id (uuid)
- user (FK)
- child (FK)
- put_in_bed_at (datetime)
- fell_asleep_at (datetime, nullable)
- woke_at (datetime, nullable)
- out_of_bed_at (datetime, nullable)
- notes (text, nullable)
- created_at, updated_at

### NightSleep
- id (uuid)
- user (FK)
- child (FK)
- put_in_bed_at (datetime)
- fell_asleep_at (datetime, nullable)
- final_wake_at (datetime, nullable)
- out_of_bed_at (datetime, nullable)
- notes (text, nullable)
- created_at, updated_at

### NightWaking
- id (uuid)
- night_sleep (FK -> NightSleep, related_name="wakings")
- awake_at (datetime) ✅ time awake
- back_asleep_at (datetime, nullable) ✅ time asleep again
- notes (text, nullable)
- created_at, updated_at

---

## Indexing
- Index all event tables by (user_id, occurred/start/put_in_bed datetime)
- NightWaking indexed by (night_sleep_id, awake_at)

---

## RLS (Important Note)
Because we are using Django auth (not Supabase Auth), we do NOT rely on Supabase Row Level Security for user access.
Access control is enforced by Django views (user must own the record).

(If you later want Supabase Auth + RLS, we can add it in v2.)
