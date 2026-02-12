# Yawn to Dawn Sleep Tracker — Project Overview

## Goal
Build a child sleep tracking web app with:
- Customer-facing pages where parents log in via Google and track daily sleep + feeds
- Admin center where admins log in and monitor customer schedules and logs

Project name: **Yawn to Dawn Sleep Tracker**

## Core Customer Inputs
All entries support optional **notes/comments**.

### Bottle Feed
- timing (datetime)
- volume in **ml** or **oz**

### Breastfeed
- timing (datetime)
- duration (minutes)

### Nap
- time put in bed
- time asleep
- time awake
- time taken out of bed

### Night Sleep
- time put in bed
- time asleep
- multiple wake cycles:
  - time awake
  - time back asleep
- final time awake
- time out of bed

## Admin Needs
- View logs per customer **chronologically**
- Day-by-day view from morning → night
- Ability to filter by date range and customer

## Visual Design
- App background: `#f6f6f6`
- Log cards: `#e9d0ce`
- Highlight text: `#cc787d`
- Logo: `assets/logo.png` (copy from provided file)

## Non-Goals (for v1)
- Multi-child per account analytics dashboards (we can support multiple children, but keep UI simple)
- Advanced charts (optional in v2)
- Native mobile app (web app is mobile-first)
