"""
Timeline aggregation service — per docs/03_backend_views_and_routes.md.

Builds a chronological list of TimelineItem dicts for a given user, child, and date.
Also provides calendar helpers (active dates for a month).
"""

import calendar
from dataclasses import dataclass, asdict
from datetime import date, datetime, time, timedelta
from typing import Optional

from django.db.models import Q
from django.utils import timezone

from tracker.models import BottleFeed, BreastFeed, Nap, NightSleep, NightWaking


@dataclass
class TimelineItem:
    """Unified timeline entry for rendering."""
    timestamp: datetime
    entry_type: str          # bottle | breast | nap | night | waking
    summary: str
    details: str
    notes: str
    edit_type: str           # key into _MODEL_MAP for edit/delete URL
    entry_id: str            # UUID as string
    parent_night_id: Optional[str] = None  # for wakings only


def build_timeline(user, child, selected_date: date) -> list[dict]:
    """
    Fetch all events for *child* on *selected_date*, convert to TimelineItems,
    sort chronologically, and return as list of dicts.

    Night sleep that starts on the selected date (or ends the next morning)
    is included.  Each NightSleep is expanded into multiple items
    (put in bed, fell asleep, wakings, final wake, out of bed).
    """
    if not child:
        return []

    # Day window — events whose primary timestamp falls on this date
    day_start = timezone.make_aware(datetime.combine(selected_date, time.min))
    day_end = timezone.make_aware(datetime.combine(selected_date + timedelta(days=1), time.min))

    items: list[TimelineItem] = []

    # ── Bottle feeds ─────────────────────────────────────────────────
    for bf in BottleFeed.objects.filter(
        user=user, child=child,
        occurred_at__gte=day_start, occurred_at__lt=day_end,
    ):
        vol = f"{bf.volume_ml} ml" if bf.volume_ml else f"{bf.volume_oz} oz"
        items.append(TimelineItem(
            timestamp=bf.occurred_at,
            entry_type="bottle",
            summary=f"Bottle — {vol}",
            details=f"{bf.occurred_at:%H:%M}",
            notes=bf.notes or "",
            edit_type="bottle",
            entry_id=str(bf.pk),
        ))

    # ── Breastfeeds ──────────────────────────────────────────────────
    for br in BreastFeed.objects.filter(
        user=user, child=child,
        started_at__gte=day_start, started_at__lt=day_end,
    ):
        items.append(TimelineItem(
            timestamp=br.started_at,
            entry_type="breast",
            summary=f"Breastfeed — {br.duration_minutes} min",
            details=f"{br.started_at:%H:%M}",
            notes=br.notes or "",
            edit_type="breast",
            entry_id=str(br.pk),
        ))

    # ── Naps ─────────────────────────────────────────────────────────
    for nap in Nap.objects.filter(
        user=user, child=child,
        put_in_bed_at__gte=day_start, put_in_bed_at__lt=day_end,
    ):
        detail_parts = [f"in bed {nap.put_in_bed_at:%H:%M}"]
        if nap.fell_asleep_at:
            detail_parts.append(f"asleep {nap.fell_asleep_at:%H:%M}")
        if nap.woke_at:
            detail_parts.append(f"awake {nap.woke_at:%H:%M}")
        if nap.out_of_bed_at:
            detail_parts.append(f"out {nap.out_of_bed_at:%H:%M}")
        items.append(TimelineItem(
            timestamp=nap.put_in_bed_at,
            entry_type="nap",
            summary="Nap",
            details=", ".join(detail_parts),
            notes=nap.notes or "",
            edit_type="nap",
            entry_id=str(nap.pk),
        ))

    # ── Night sleeps (expand into multiple timeline items) ───────────
    nights = NightSleep.objects.filter(
        user=user, child=child,
        put_in_bed_at__gte=day_start, put_in_bed_at__lt=day_end,
    ).prefetch_related("wakings")

    for ns in nights:
        detail_parts = [f"in bed {ns.put_in_bed_at:%H:%M}"]
        if ns.fell_asleep_at:
            detail_parts.append(f"asleep {ns.fell_asleep_at:%H:%M}")
        if ns.final_wake_at:
            detail_parts.append(f"wake {ns.final_wake_at:%H:%M}")
        if ns.out_of_bed_at:
            detail_parts.append(f"out {ns.out_of_bed_at:%H:%M}")

        # Main night item
        items.append(TimelineItem(
            timestamp=ns.put_in_bed_at,
            entry_type="night",
            summary="Night",
            details=", ".join(detail_parts),
            notes=ns.notes or "",
            edit_type="night",
            entry_id=str(ns.pk),
        ))

        # Waking sub-items
        for w in ns.wakings.all():
            w_details = f"awake {w.awake_at:%H:%M}"
            if w.back_asleep_at:
                w_details += f", asleep {w.back_asleep_at:%H:%M}"
            items.append(TimelineItem(
                timestamp=w.awake_at,
                entry_type="waking",
                summary="Waking",
                details=w_details,
                notes=w.notes or "",
                edit_type="waking",
                entry_id=str(w.pk),
                parent_night_id=str(ns.pk),
            ))

    # Sort everything chronologically
    items.sort(key=lambda i: i.timestamp)

    return [asdict(i) for i in items]


# ── Calendar helpers ─────────────────────────────────────────────────────

def get_active_dates(user, child, year: int, month: int) -> set[date]:
    """
    Return the set of dates in the given month that have at least one log entry.
    Used to highlight calendar days that contain data.
    """
    if not child:
        return set()

    month_start = timezone.make_aware(datetime(year, month, 1))
    _, last_day = calendar.monthrange(year, month)
    month_end = timezone.make_aware(datetime(year, month, last_day, 23, 59, 59))

    dates: set[date] = set()

    for dt_val in BottleFeed.objects.filter(
        user=user, child=child,
        occurred_at__gte=month_start, occurred_at__lte=month_end,
    ).values_list("occurred_at", flat=True):
        dates.add(dt_val.date() if hasattr(dt_val, 'date') else dt_val)

    for dt_val in BreastFeed.objects.filter(
        user=user, child=child,
        started_at__gte=month_start, started_at__lte=month_end,
    ).values_list("started_at", flat=True):
        dates.add(dt_val.date() if hasattr(dt_val, 'date') else dt_val)

    for dt_val in Nap.objects.filter(
        user=user, child=child,
        put_in_bed_at__gte=month_start, put_in_bed_at__lte=month_end,
    ).values_list("put_in_bed_at", flat=True):
        dates.add(dt_val.date() if hasattr(dt_val, 'date') else dt_val)

    for dt_val in NightSleep.objects.filter(
        user=user, child=child,
        put_in_bed_at__gte=month_start, put_in_bed_at__lte=month_end,
    ).values_list("put_in_bed_at", flat=True):
        dates.add(dt_val.date() if hasattr(dt_val, 'date') else dt_val)

    # Night wakings (joined through night_sleep)
    for dt_val in NightWaking.objects.filter(
        night_sleep__user=user, night_sleep__child=child,
        awake_at__gte=month_start, awake_at__lte=month_end,
    ).values_list("awake_at", flat=True):
        dates.add(dt_val.date() if hasattr(dt_val, 'date') else dt_val)

    return dates


def build_calendar_weeks(year: int, month: int, selected: date, active_dates: set[date]) -> dict:
    """
    Build a data structure the template can iterate over to render a month
    calendar grid.

    Returns a dict with:
      - month_name: str
      - year: int
      - prev_year, prev_month: ints for the previous month
      - next_year, next_month: ints for the next month
      - day_names: ["Mon", "Tue", ...]
      - weeks: list of lists, each inner list has 7 day-dicts (or None for blanks)
        day-dict: { "day": int, "date_str": "YYYY-MM-DD", "is_today": bool,
                     "is_selected": bool, "has_logs": bool }
    """
    cal = calendar.Calendar(firstweekday=0)  # Monday start
    today = timezone.localdate()

    weeks: list[list] = []
    for week in cal.monthdayscalendar(year, month):
        row = []
        for d in week:
            if d == 0:
                row.append(None)
            else:
                dt = date(year, month, d)
                row.append({
                    "day": d,
                    "date_str": dt.strftime("%Y-%m-%d"),
                    "is_today": dt == today,
                    "is_selected": dt == selected,
                    "has_logs": dt in active_dates,
                })
        weeks.append(row)

    # Previous / next month for navigation arrows
    if month == 1:
        prev_year, prev_month = year - 1, 12
    else:
        prev_year, prev_month = year, month - 1

    if month == 12:
        next_year, next_month = year + 1, 1
    else:
        next_year, next_month = year, month + 1

    return {
        "month_name": calendar.month_name[month],
        "year": year,
        "month": month,
        "prev_year": prev_year,
        "prev_month": prev_month,
        "next_year": next_year,
        "next_month": next_month,
        "day_names": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "weeks": weeks,
    }
