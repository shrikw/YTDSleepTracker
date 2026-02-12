"""
Tracker forms — per docs/04_frontend_mobile_ux.md field specs.

Each form uses datetime-local inputs, numeric fields, and a notes textarea.
"""

from django import forms
from django.core.exceptions import ValidationError

from .models import BottleFeed, BreastFeed, Child, Nap, NightSleep, NightWaking


# ── Shared widget attrs ──────────────────────────────────────────────────

_DT_ATTRS = {"type": "datetime-local", "class": "form-control"}
_NUM_ATTRS = {"type": "number", "step": "0.1", "min": "0", "class": "form-control"}
_INT_ATTRS = {"type": "number", "step": "1", "min": "0", "class": "form-control"}
_TEXT_ATTRS = {"rows": 3, "placeholder": "Notes (optional)", "class": "form-control"}


# ── Child form ───────────────────────────────────────────────────────────

class ChildForm(forms.ModelForm):
    class Meta:
        model = Child
        fields = ["name", "date_of_birth"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Child's name"}),
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
        }


# ── Bottle Feed form ────────────────────────────────────────────────────

class BottleFeedForm(forms.ModelForm):
    class Meta:
        model = BottleFeed
        fields = ["occurred_at", "volume_ml", "volume_oz", "notes"]
        widgets = {
            "occurred_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "volume_ml": forms.NumberInput(attrs={**_NUM_ATTRS, "placeholder": "ml"}),
            "volume_oz": forms.NumberInput(attrs={**_NUM_ATTRS, "placeholder": "oz"}),
            "notes": forms.Textarea(attrs=_TEXT_ATTRS),
        }

    def clean(self):
        cleaned = super().clean()
        ml = cleaned.get("volume_ml")
        oz = cleaned.get("volume_oz")
        if not ml and not oz:
            raise ValidationError("Please enter volume in ml or oz (or both).")
        return cleaned


# ── Breastfeed form ──────────────────────────────────────────────────────

class BreastFeedForm(forms.ModelForm):
    class Meta:
        model = BreastFeed
        fields = ["started_at", "duration_minutes", "notes"]
        widgets = {
            "started_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "duration_minutes": forms.NumberInput(attrs={**_INT_ATTRS, "placeholder": "Minutes"}),
            "notes": forms.Textarea(attrs=_TEXT_ATTRS),
        }


# ── Nap form ─────────────────────────────────────────────────────────────

class NapForm(forms.ModelForm):
    class Meta:
        model = Nap
        fields = ["put_in_bed_at", "fell_asleep_at", "woke_at", "out_of_bed_at", "notes"]
        widgets = {
            "put_in_bed_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "fell_asleep_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "woke_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "out_of_bed_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "notes": forms.Textarea(attrs=_TEXT_ATTRS),
        }


# ── Night Sleep form ─────────────────────────────────────────────────────

class NightSleepForm(forms.ModelForm):
    class Meta:
        model = NightSleep
        fields = ["put_in_bed_at", "fell_asleep_at", "final_wake_at", "out_of_bed_at", "notes"]
        widgets = {
            "put_in_bed_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "fell_asleep_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "final_wake_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "out_of_bed_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "notes": forms.Textarea(attrs=_TEXT_ATTRS),
        }


# ── Night Waking form ───────────────────────────────────────────────────

class NightWakingForm(forms.ModelForm):
    class Meta:
        model = NightWaking
        fields = ["awake_at", "back_asleep_at", "notes"]
        widgets = {
            "awake_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "back_asleep_at": forms.DateTimeInput(attrs=_DT_ATTRS),
            "notes": forms.Textarea(attrs=_TEXT_ATTRS),
        }
