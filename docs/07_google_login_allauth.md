# Google Login (Django Allauth)

## Packages
- django-allauth

## Flow
- Customer taps “Sign in with Google”
- After Google OAuth completes, user is created/updated in Django
- All logging is associated with Django user id

## Required Config
- Google OAuth client ID + secret
- Callback URL:
  - https://YOUR_DOMAIN/accounts/google/login/callback/

## Admin Login
- Admins use `/admin/` with username/password
- Mark staff users as `is_staff = True`
- Create superuser for management
