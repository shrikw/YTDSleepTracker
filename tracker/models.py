"""
Tracker models — per docs/02_database_schema.md.

All event tables use UUID primary keys.
Indexes as specified: (user_id, datetime) on events; (night_sleep_id, awake_at) on wakings.
"""

import uuid

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


# ── Child ────────────────────────────────────────────────────────────────

class Child(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="children",
    )
    name = models.CharField(max_length=120, blank=True, default="")
    date_of_birth = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "children"
        ordering = ["name"]

    def __str__(self):
        return self.name or f"Child {str(self.id)[:8]}"


# ── Bottle Feed ──────────────────────────────────────────────────────────

class BottleFeed(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bottle_feeds",
    )
    child = models.ForeignKey(
        Child,
        on_delete=models.CASCADE,
        related_name="bottle_feeds",
    )
    occurred_at = models.DateTimeField()
    volume_ml = models.DecimalField(max_digits=7, decimal_places=1, null=True, blank=True)
    volume_oz = models.DecimalField(max_digits=7, decimal_places=1, null=True, blank=True)
    notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-occurred_at"]
        indexes = [
            models.Index(fields=["user", "occurred_at"], name="bf_user_occurred"),
        ]

    def clean(self):
        if not self.volume_ml and not self.volume_oz:
            raise ValidationError("At least one of volume_ml or volume_oz must be provided.")

    def __str__(self):
        vol = f"{self.volume_ml} ml" if self.volume_ml else f"{self.volume_oz} oz"
        return f"Bottle {vol} @ {self.occurred_at:%H:%M}"


# ── Breastfeed ───────────────────────────────────────────────────────────

class BreastFeed(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="breast_feeds",
    )
    child = models.ForeignKey(
        Child,
        on_delete=models.CASCADE,
        related_name="breast_feeds",
    )
    started_at = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField()
    notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-started_at"]
        indexes = [
            models.Index(fields=["user", "started_at"], name="brf_user_started"),
        ]

    def __str__(self):
        return f"Breastfeed {self.duration_minutes} min @ {self.started_at:%H:%M}"


# ── Nap ──────────────────────────────────────────────────────────────────

class Nap(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="naps",
    )
    child = models.ForeignKey(
        Child,
        on_delete=models.CASCADE,
        related_name="naps",
    )
    put_in_bed_at = models.DateTimeField()
    fell_asleep_at = models.DateTimeField(null=True, blank=True)
    woke_at = models.DateTimeField(null=True, blank=True)
    out_of_bed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-put_in_bed_at"]
        indexes = [
            models.Index(fields=["user", "put_in_bed_at"], name="nap_user_bed"),
        ]

    def __str__(self):
        return f"Nap @ {self.put_in_bed_at:%H:%M}"


# ── Night Sleep ──────────────────────────────────────────────────────────

class NightSleep(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="night_sleeps",
    )
    child = models.ForeignKey(
        Child,
        on_delete=models.CASCADE,
        related_name="night_sleeps",
    )
    put_in_bed_at = models.DateTimeField()
    fell_asleep_at = models.DateTimeField(null=True, blank=True)
    final_wake_at = models.DateTimeField(null=True, blank=True)
    out_of_bed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "night sleeps"
        ordering = ["-put_in_bed_at"]
        indexes = [
            models.Index(fields=["user", "put_in_bed_at"], name="ns_user_bed"),
        ]

    def __str__(self):
        return f"Night @ {self.put_in_bed_at:%H:%M}"


# ── Night Waking ─────────────────────────────────────────────────────────

class NightWaking(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    night_sleep = models.ForeignKey(
        NightSleep,
        on_delete=models.CASCADE,
        related_name="wakings",
    )
    awake_at = models.DateTimeField()
    back_asleep_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["awake_at"]
        indexes = [
            models.Index(fields=["night_sleep", "awake_at"], name="nw_ns_awake"),
        ]

    def __str__(self):
        return f"Waking @ {self.awake_at:%H:%M}"
