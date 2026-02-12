import os
import sys

from django.apps import AppConfig


class TrackerConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tracker'

    def ready(self):
        # Auto-create admin superuser from env vars on server startup.
        # Only run in the main process (not in migrations, shell, etc.)
        if 'runserver' in sys.argv or 'gunicorn' in sys.argv[0] if sys.argv else False:
            from django.core.management import call_command
            try:
                call_command('ensure_admin')
            except Exception:
                # DB might not be migrated yet — silently skip
                pass
