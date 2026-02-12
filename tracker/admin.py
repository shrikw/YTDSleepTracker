"""
Tracker admin registration — per docs/00_project_overview.md admin needs.

Admins can view/edit all customers and logs with search + filters.
Every log list shows the client (user) name/email and child name
so admins can track by client name and ID.
"""

from django.contrib import admin
from django.contrib.auth import get_user_model

from .models import (
    BottleFeed,
    BreastFeed,
    Child,
    Nap,
    NightSleep,
    NightWaking,
)

User = get_user_model()


# ── Custom filter: pick a client from a dropdown ─────────────────────────

class ClientFilter(admin.SimpleListFilter):
    title = "client"
    parameter_name = "client_id"

    def lookups(self, request, model_admin):
        users = User.objects.filter(children__isnull=False).distinct().order_by("username")
        return [(u.pk, f"{u.get_full_name() or u.username} ({u.email})") for u in users]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(user_id=self.value())
        return queryset


class ChildFilter(admin.SimpleListFilter):
    title = "child"
    parameter_name = "child_id"

    def lookups(self, request, model_admin):
        children = Child.objects.select_related("user").order_by("name")
        return [
            (c.pk, f"{c.name or 'Unnamed'} — {c.user.get_full_name() or c.user.username}")
            for c in children
        ]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(child_id=self.value())
        return queryset


class WakingClientFilter(admin.SimpleListFilter):
    """Client filter for NightWaking (goes through night_sleep)."""
    title = "client"
    parameter_name = "client_id"

    def lookups(self, request, model_admin):
        users = User.objects.filter(night_sleeps__isnull=False).distinct().order_by("username")
        return [(u.pk, f"{u.get_full_name() or u.username} ({u.email})") for u in users]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(night_sleep__user_id=self.value())
        return queryset


class WakingChildFilter(admin.SimpleListFilter):
    """Child filter for NightWaking (goes through night_sleep)."""
    title = "child"
    parameter_name = "child_id"

    def lookups(self, request, model_admin):
        children = Child.objects.select_related("user").order_by("name")
        return [
            (c.pk, f"{c.name or 'Unnamed'} — {c.user.get_full_name() or c.user.username}")
            for c in children
        ]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(night_sleep__child_id=self.value())
        return queryset


# ── Child ────────────────────────────────────────────────────────────────

@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ("name", "client_name", "client_email", "client_id_display", "date_of_birth", "created_at")
    list_filter = ("created_at",)
    search_fields = ("name", "user__username", "user__first_name", "user__last_name", "user__email", "user__id")
    raw_id_fields = ("user",)

    @admin.display(description="Client Name", ordering="user__first_name")
    def client_name(self, obj):
        return obj.user.get_full_name() or obj.user.username

    @admin.display(description="Client Email", ordering="user__email")
    def client_email(self, obj):
        return obj.user.email

    @admin.display(description="Client ID", ordering="user__id")
    def client_id_display(self, obj):
        return obj.user.pk


# ── Bottle Feed ──────────────────────────────────────────────────────────

@admin.register(BottleFeed)
class BottleFeedAdmin(admin.ModelAdmin):
    list_display = ("child", "client_name", "client_id_display", "occurred_at", "volume_ml", "volume_oz", "notes_short")
    list_filter = (ClientFilter, ChildFilter, "occurred_at")
    search_fields = ("child__name", "user__username", "user__first_name", "user__last_name", "user__email", "user__id")
    raw_id_fields = ("user", "child")
    date_hierarchy = "occurred_at"

    @admin.display(description="Client", ordering="user__first_name")
    def client_name(self, obj):
        return obj.user.get_full_name() or obj.user.username

    @admin.display(description="Client ID", ordering="user__id")
    def client_id_display(self, obj):
        return obj.user.pk

    @admin.display(description="Notes")
    def notes_short(self, obj):
        return (obj.notes or "")[:60]


# ── Breastfeed ───────────────────────────────────────────────────────────

@admin.register(BreastFeed)
class BreastFeedAdmin(admin.ModelAdmin):
    list_display = ("child", "client_name", "client_id_display", "started_at", "duration_minutes", "notes_short")
    list_filter = (ClientFilter, ChildFilter, "started_at")
    search_fields = ("child__name", "user__username", "user__first_name", "user__last_name", "user__email", "user__id")
    raw_id_fields = ("user", "child")
    date_hierarchy = "started_at"

    @admin.display(description="Client", ordering="user__first_name")
    def client_name(self, obj):
        return obj.user.get_full_name() or obj.user.username

    @admin.display(description="Client ID", ordering="user__id")
    def client_id_display(self, obj):
        return obj.user.pk

    @admin.display(description="Notes")
    def notes_short(self, obj):
        return (obj.notes or "")[:60]


# ── Nap ──────────────────────────────────────────────────────────────────

@admin.register(Nap)
class NapAdmin(admin.ModelAdmin):
    list_display = ("child", "client_name", "client_id_display", "put_in_bed_at", "fell_asleep_at", "woke_at", "out_of_bed_at")
    list_filter = (ClientFilter, ChildFilter, "put_in_bed_at")
    search_fields = ("child__name", "user__username", "user__first_name", "user__last_name", "user__email", "user__id")
    raw_id_fields = ("user", "child")
    date_hierarchy = "put_in_bed_at"

    @admin.display(description="Client", ordering="user__first_name")
    def client_name(self, obj):
        return obj.user.get_full_name() or obj.user.username

    @admin.display(description="Client ID", ordering="user__id")
    def client_id_display(self, obj):
        return obj.user.pk


# ── Night Sleep ──────────────────────────────────────────────────────────

class NightWakingInline(admin.TabularInline):
    model = NightWaking
    extra = 0
    fields = ("awake_at", "back_asleep_at", "notes")


@admin.register(NightSleep)
class NightSleepAdmin(admin.ModelAdmin):
    list_display = ("child", "client_name", "client_id_display", "put_in_bed_at", "fell_asleep_at", "final_wake_at", "out_of_bed_at")
    list_filter = (ClientFilter, ChildFilter, "put_in_bed_at")
    search_fields = ("child__name", "user__username", "user__first_name", "user__last_name", "user__email", "user__id")
    raw_id_fields = ("user", "child")
    date_hierarchy = "put_in_bed_at"
    inlines = [NightWakingInline]

    @admin.display(description="Client", ordering="user__first_name")
    def client_name(self, obj):
        return obj.user.get_full_name() or obj.user.username

    @admin.display(description="Client ID", ordering="user__id")
    def client_id_display(self, obj):
        return obj.user.pk


# ── Night Waking ─────────────────────────────────────────────────────────

@admin.register(NightWaking)
class NightWakingAdmin(admin.ModelAdmin):
    list_display = ("night_sleep", "child_name", "client_name", "client_id_display", "awake_at", "back_asleep_at", "notes_short")
    list_filter = (WakingClientFilter, WakingChildFilter, "awake_at")
    search_fields = (
        "night_sleep__child__name",
        "night_sleep__user__username",
        "night_sleep__user__first_name",
        "night_sleep__user__last_name",
        "night_sleep__user__email",
    )
    raw_id_fields = ("night_sleep",)

    @admin.display(description="Child")
    def child_name(self, obj):
        return obj.night_sleep.child.name or "Unnamed"

    @admin.display(description="Client")
    def client_name(self, obj):
        u = obj.night_sleep.user
        return u.get_full_name() or u.username

    @admin.display(description="Client ID")
    def client_id_display(self, obj):
        return obj.night_sleep.user.pk

    @admin.display(description="Notes")
    def notes_short(self, obj):
        return (obj.notes or "")[:60]
