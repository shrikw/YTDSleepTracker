"""
Tracker app URL patterns — per docs/03_backend_views_and_routes.md.
"""

from django.urls import path
from django.views.generic import RedirectView

from . import views
from . import views_admin

app_name = "tracker"

urlpatterns = [
    # / → redirect to /dashboard/
    path("", RedirectView.as_view(pattern_name="tracker:dashboard", permanent=False), name="home"),

    # Dashboard (today)
    path("dashboard/", views.dashboard, name="dashboard"),

    # Day view
    path("log/<str:date_str>/", views.day_view, name="day_view"),

    # Add entries
    path("add/bottle/", views.add_bottle, name="add_bottle"),
    path("add/breast/", views.add_breast, name="add_breast"),
    path("add/nap/", views.add_nap, name="add_nap"),
    path("add/night/", views.add_night, name="add_night"),

    # Night detail + waking
    path("night/<uuid:night_id>/", views.night_detail, name="night_detail"),
    path("night/<uuid:night_id>/waking/add/", views.add_waking, name="add_waking"),

    # Generic edit / delete
    path("edit/<str:entry_type>/<uuid:entry_id>/", views.edit_entry, name="edit_entry"),
    path("delete/<str:entry_type>/<uuid:entry_id>/", views.delete_entry, name="delete_entry"),

    # Children management
    path("children/", views.children_list, name="children"),
    path("children/add/", views.add_child, name="add_child"),
    path("children/<uuid:child_id>/edit/", views.edit_child, name="edit_child"),

    # Admin dashboard (staff-only)
    path("admin-dashboard/", views_admin.admin_dashboard, name="admin_dashboard"),
]
