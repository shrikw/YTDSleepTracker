# Frontend (Django Templates) — Mobile-First UX

## Design Principles
- Fast daily logging with minimal typing
- Large touch targets
- Forms optimized for phone screens
- "Add Entry" flows should take < 10 seconds

## Theme Tokens (CSS Variables)
- background: #f6f6f6
- log cards: #e9d0ce
- highlight: #cc787d

## Layout
### Top Nav (sticky)
- Logo (left)
- Date selector (center)
- Account menu (right)

### Dashboard (Today)
- "Quick Add" buttons:
  - Bottle
  - Breast
  - Nap
  - Night
- Timeline list (chronological)
  - Each item is a card using `#e9d0ce`
  - Type label uses highlight `#cc787d`

### Forms
Each form uses:
- datetime-local input for timing fields
- numeric input for volume/duration
- textarea for notes/comments

#### Bottle Feed Form
- Timing (datetime-local)
- Volume input:
  - toggle: ml / oz
  - numeric field
- Notes

#### Breastfeed Form
- Start time (datetime-local)
- Duration (minutes)
- Notes

#### Nap Form
- Put in bed (datetime-local)
- Fell asleep (optional)
- Woke up (optional)
- Out of bed (optional)
- Notes

#### Night Form
- Put in bed
- Fell asleep (optional)
- Final wake (optional)
- Out of bed (optional)
- Notes
After creating a Night entry:
- show "Add waking" button repeatedly

#### Add Night Waking
- Awake at (datetime-local)
- Back asleep at (optional)
- Notes

## Timeline Card Content (Examples)
- Bottle: "Bottle — 120 ml" + time + notes
- Breast: "Breastfeed — 18 min" + time + notes
- Nap: "Nap — in bed 10:05, asleep 10:20, awake 11:10" + notes
- Night: "Night — in bed 19:30, asleep 20:00, out 06:30" + notes
- Waking: "Waking — awake 01:12, asleep 01:35" + notes

## Accessibility
- High contrast for important labels using #cc787d
- Clear error messages under fields
- Avoid tiny text (min 16px)
