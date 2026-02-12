"""
Management command: ensure_admin

Creates (or updates) a Django superuser from environment variables:
  DJANGO_ADMIN_USERNAME
  DJANGO_ADMIN_EMAIL
  DJANGO_ADMIN_PASSWORD

If the user already exists, the password and email are updated to match
the env values. If any of the three vars are missing, the command skips
silently (no error).
"""

import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create or update the admin superuser from environment variables."

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_ADMIN_USERNAME")
        email = os.environ.get("DJANGO_ADMIN_EMAIL", "")
        password = os.environ.get("DJANGO_ADMIN_PASSWORD")

        if not username or not password:
            self.stdout.write(self.style.WARNING(
                "DJANGO_ADMIN_USERNAME or DJANGO_ADMIN_PASSWORD not set — skipping admin creation."
            ))
            return

        User = get_user_model()

        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "email": email,
                "is_staff": True,
                "is_superuser": True,
            },
        )

        if created:
            user.set_password(password)
            user.save()
            self.stdout.write(self.style.SUCCESS(
                f"Superuser '{username}' created successfully."
            ))
        else:
            # Update password and email in case they changed in .env
            changed = False
            if not user.check_password(password):
                user.set_password(password)
                changed = True
            if user.email != email:
                user.email = email
                changed = True
            if not user.is_staff or not user.is_superuser:
                user.is_staff = True
                user.is_superuser = True
                changed = True
            if changed:
                user.save()
                self.stdout.write(self.style.SUCCESS(
                    f"Superuser '{username}' updated."
                ))
            else:
                self.stdout.write(self.style.SUCCESS(
                    f"Superuser '{username}' already exists and is up to date."
                ))
