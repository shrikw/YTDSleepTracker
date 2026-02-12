# Supabase Setup (Postgres)

## 1) Create Supabase Project
- Create project in Supabase
- Save DB connection string:
  - host, db, user, password, port

## 2) Django Database Config
Use `DATABASE_URL` in `.env` pointing to Supabase Postgres.

Example (format varies by Supabase):
postgres://USER:PASSWORD@HOST:PORT/DBNAME

## 3) Run Migrations Against Supabase
From your local dev machine:
- set DATABASE_URL to Supabase
- run:
  - python manage.py migrate

This creates tables in Supabase.

## 4) Verify Tables
In Supabase SQL editor, confirm:
- tracker_child
- tracker_bottlefeed
- tracker_breastfeed
- tracker_nap
- tracker_nightsleep
- tracker_nightwaking

## 5) Backups
Enable Supabase backups (recommended).

