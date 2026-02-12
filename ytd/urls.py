"""
Root URL configuration for Yawn to Dawn (ytd).

Routes per docs/03_backend_views_and_routes.md.
"""

from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    # Admin center
    path("admin/", admin.site.urls),
    # django-allauth (Google login, signup, logout, etc.)
    path("accounts/", include("allauth.urls")),
    # Customer-facing tracker routes
    path("", include("tracker.urls")),
]
