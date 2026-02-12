"""
Admin dashboard view — staff-only page with calendar + timeline per client/child.

Accessible at /admin-dashboard/.
"""

from datetime import datetime

from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import get_user_model
from django.shortcuts import render
from django.utils import timezone

from .models import Child
from .services.timeline import build_calendar_weeks, build_timeline, get_active_dates

User = get_user_model()


@staff_member_required
def admin_dashboard(request):
    # ── All clients that have at least one child ─────────────────────
    clients = (
        User.objects
        .filter(children__isnull=False)
        .distinct()
        .order_by("username")
    )

    # ── Parse query params ───────────────────────────────────────────
    client_id = request.GET.get("client_id")
    child_id = request.GET.get("child_id")
    date_str = request.GET.get("date")

    selected_client = None
    selected_child = None
    selected_date = timezone.localdate()
    timeline = []

    # Resolve client
    if client_id:
        try:
            selected_client = User.objects.get(pk=client_id)
        except (User.DoesNotExist, ValueError):
            selected_client = None

    # Resolve child (default to client's first child)
    if selected_client:
        client_children = Child.objects.filter(user=selected_client).order_by("name")
        if child_id:
            selected_child = client_children.filter(pk=child_id).first()
        if not selected_child:
            selected_child = client_children.first()
    else:
        client_children = Child.objects.none()

    # Resolve date
    if date_str:
        try:
            selected_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except (ValueError, TypeError):
            pass

    # ── Calendar data ────────────────────────────────────────────────
    try:
        cal_year = int(request.GET.get("cal_year", selected_date.year))
        cal_month = int(request.GET.get("cal_month", selected_date.month))
    except (ValueError, TypeError):
        cal_year, cal_month = selected_date.year, selected_date.month

    active_dates = set()
    if selected_client and selected_child:
        active_dates = get_active_dates(selected_client, selected_child, cal_year, cal_month)
        timeline = build_timeline(selected_client, selected_child, selected_date)

    cal = build_calendar_weeks(cal_year, cal_month, selected_date, active_dates)

    return render(request, "tracker/admin_dashboard.html", {
        "clients": clients,
        "selected_client": selected_client,
        "client_children": client_children if selected_client else [],
        "selected_child": selected_child,
        "selected_date": selected_date,
        "timeline": timeline,
        "cal": cal,
    })
