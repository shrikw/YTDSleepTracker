"""
Tracker views — routes per docs/03_backend_views_and_routes.md.

Ownership enforced: every event query filters by request.user.
"""

from datetime import date, datetime, time, timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import (
    BottleFeedForm,
    BreastFeedForm,
    ChildForm,
    NapForm,
    NightSleepForm,
    NightWakingForm,
)
from .models import BottleFeed, BreastFeed, Child, Nap, NightSleep, NightWaking
from .services.timeline import build_calendar_weeks, build_timeline, get_active_dates


# ── Helpers ──────────────────────────────────────────────────────────────

def _get_active_child(request):
    """Return the first child for the logged-in user, or None."""
    return Child.objects.filter(user=request.user).first()


def _parse_date(date_str):
    """Parse YYYY-MM-DD string into a date object; default to today."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return timezone.localdate()


# ── MODEL MAP (for generic edit/delete) ──────────────────────────────────

_MODEL_MAP = {
    "bottle": (BottleFeed, BottleFeedForm),
    "breast": (BreastFeed, BreastFeedForm),
    "nap": (Nap, NapForm),
    "night": (NightSleep, NightSleepForm),
    "waking": (NightWaking, NightWakingForm),
}

_TEMPLATE_MAP = {
    "bottle": "tracker/form_bottle.html",
    "breast": "tracker/form_breast.html",
    "nap": "tracker/form_nap.html",
    "night": "tracker/form_night.html",
    "waking": "tracker/form_waking.html",
}


# ── Dashboard (today) ───────────────────────────────────────────────────

def _build_calendar_context(request, child, selected):
    """Build calendar context for sidebar rendering."""
    # Allow month override via ?cal_year=&cal_month= query params
    try:
        cal_year = int(request.GET.get("cal_year", selected.year))
        cal_month = int(request.GET.get("cal_month", selected.month))
    except (ValueError, TypeError):
        cal_year, cal_month = selected.year, selected.month

    active_dates = get_active_dates(request.user, child, cal_year, cal_month) if child else set()
    cal = build_calendar_weeks(cal_year, cal_month, selected, active_dates)
    return cal


@login_required
def dashboard(request):
    child = _get_active_child(request)
    today = timezone.localdate()
    timeline = build_timeline(request.user, child, today) if child else []
    cal = _build_calendar_context(request, child, today)
    return render(request, "tracker/dashboard.html", {
        "child": child,
        "selected_date": today,
        "timeline": timeline,
        "cal": cal,
    })


# ── Day view ─────────────────────────────────────────────────────────────

@login_required
def day_view(request, date_str):
    child = _get_active_child(request)
    selected = _parse_date(date_str)
    timeline = build_timeline(request.user, child, selected) if child else []
    cal = _build_calendar_context(request, child, selected)
    return render(request, "tracker/day_view.html", {
        "child": child,
        "selected_date": selected,
        "timeline": timeline,
        "cal": cal,
    })


# ── Add Bottle ───────────────────────────────────────────────────────────

@login_required
def add_bottle(request):
    child = _get_active_child(request)
    if not child:
        messages.error(request, "Please add a child profile first.")
        return redirect("tracker:children")
    if request.method == "POST":
        form = BottleFeedForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.child = child
            obj.save()
            messages.success(request, "Bottle feed logged.")
            return redirect("tracker:dashboard")
    else:
        form = BottleFeedForm(initial={"occurred_at": timezone.localtime().strftime("%Y-%m-%dT%H:%M")})
    return render(request, "tracker/form_bottle.html", {"form": form, "child": child})


# ── Add Breastfeed ───────────────────────────────────────────────────────

@login_required
def add_breast(request):
    child = _get_active_child(request)
    if not child:
        messages.error(request, "Please add a child profile first.")
        return redirect("tracker:children")
    if request.method == "POST":
        form = BreastFeedForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.child = child
            obj.save()
            messages.success(request, "Breastfeed logged.")
            return redirect("tracker:dashboard")
    else:
        form = BreastFeedForm(initial={"started_at": timezone.localtime().strftime("%Y-%m-%dT%H:%M")})
    return render(request, "tracker/form_breast.html", {"form": form, "child": child})


# ── Add Nap ──────────────────────────────────────────────────────────────

@login_required
def add_nap(request):
    child = _get_active_child(request)
    if not child:
        messages.error(request, "Please add a child profile first.")
        return redirect("tracker:children")
    if request.method == "POST":
        form = NapForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.child = child
            obj.save()
            messages.success(request, "Nap logged.")
            return redirect("tracker:dashboard")
    else:
        form = NapForm(initial={"put_in_bed_at": timezone.localtime().strftime("%Y-%m-%dT%H:%M")})
    return render(request, "tracker/form_nap.html", {"form": form, "child": child})


# ── Add Night Sleep ──────────────────────────────────────────────────────

@login_required
def add_night(request):
    child = _get_active_child(request)
    if not child:
        messages.error(request, "Please add a child profile first.")
        return redirect("tracker:children")
    if request.method == "POST":
        form = NightSleepForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.child = child
            obj.save()
            messages.success(request, "Night sleep logged.")
            return redirect("tracker:night_detail", night_id=obj.pk)
    else:
        form = NightSleepForm(initial={"put_in_bed_at": timezone.localtime().strftime("%Y-%m-%dT%H:%M")})
    return render(request, "tracker/form_night.html", {"form": form, "child": child})


# ── Night detail (show wakings + add-waking button) ──────────────────────

@login_required
def night_detail(request, night_id):
    night = get_object_or_404(NightSleep, pk=night_id, user=request.user)
    wakings = night.wakings.all()
    return render(request, "tracker/night_detail.html", {
        "night": night,
        "wakings": wakings,
    })


# ── Add Waking to Night ─────────────────────────────────────────────────

@login_required
def add_waking(request, night_id):
    night = get_object_or_404(NightSleep, pk=night_id, user=request.user)
    if request.method == "POST":
        form = NightWakingForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.night_sleep = night
            obj.save()
            messages.success(request, "Waking logged.")
            return redirect("tracker:night_detail", night_id=night.pk)
    else:
        form = NightWakingForm()
    return render(request, "tracker/form_waking.html", {
        "form": form,
        "night": night,
    })


# ── Generic Edit ─────────────────────────────────────────────────────────

@login_required
def edit_entry(request, entry_type, entry_id):
    if entry_type not in _MODEL_MAP:
        raise Http404
    model_cls, form_cls = _MODEL_MAP[entry_type]

    # Ownership check: NightWaking is owned via night_sleep → user
    if entry_type == "waking":
        obj = get_object_or_404(model_cls, pk=entry_id, night_sleep__user=request.user)
    else:
        obj = get_object_or_404(model_cls, pk=entry_id, user=request.user)

    if request.method == "POST":
        form = form_cls(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, f"{entry_type.title()} updated.")
            return redirect("tracker:dashboard")
    else:
        form = form_cls(instance=obj)

    template = _TEMPLATE_MAP[entry_type]
    return render(request, template, {"form": form, "editing": True})


# ── Generic Delete ───────────────────────────────────────────────────────

@login_required
def delete_entry(request, entry_type, entry_id):
    if entry_type not in _MODEL_MAP:
        raise Http404
    model_cls, _ = _MODEL_MAP[entry_type]

    if entry_type == "waking":
        obj = get_object_or_404(model_cls, pk=entry_id, night_sleep__user=request.user)
    else:
        obj = get_object_or_404(model_cls, pk=entry_id, user=request.user)

    if request.method == "POST":
        obj.delete()
        messages.success(request, f"{entry_type.title()} deleted.")
        return redirect("tracker:dashboard")

    return render(request, "tracker/confirm_delete.html", {
        "obj": obj,
        "entry_type": entry_type,
    })


# ── Children management ─────────────────────────────────────────────────

@login_required
def children_list(request):
    kids = Child.objects.filter(user=request.user)
    return render(request, "tracker/children.html", {"children": kids})


@login_required
def add_child(request):
    if request.method == "POST":
        form = ChildForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, f"Added {obj.name or 'child'}.")
            return redirect("tracker:children")
    else:
        form = ChildForm()
    return render(request, "tracker/form_child.html", {"form": form})


@login_required
def edit_child(request, child_id):
    child = get_object_or_404(Child, pk=child_id, user=request.user)
    if request.method == "POST":
        form = ChildForm(request.POST, instance=child)
        if form.is_valid():
            form.save()
            messages.success(request, "Child updated.")
            return redirect("tracker:children")
    else:
        form = ChildForm(instance=child)
    return render(request, "tracker/form_child.html", {"form": form, "editing": True})
