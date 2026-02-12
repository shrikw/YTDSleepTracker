# Repository Structure (Recommended)

yawn-to-dawn/
  manage.py
  requirements.txt
  .env.example
  README.md

  assets/
    logo.png   # copy from provided file

  ytd/
    settings.py
    urls.py
    wsgi.py
    asgi.py

  accounts/
    apps.py
    urls.py
    templates/
    (allauth config/hooks if needed)

  tracker/
    models.py
    admin.py
    forms.py
    services/
      timeline.py
    views.py
    urls.py
    templates/
      tracker/
        dashboard.html
        day_view.html
        form_bottle.html
        form_breast.html
        form_nap.html
        form_night.html
        form_waking.html

  static/
    css/
      theme.css
    img/
      logo.png

  scripts/
    copy_logo.md
