# CatLX MVP

CatLX is a classified platform for lost, found, and adoption cats. This MVP uses Django + DRF with server-rendered templates, Leaflet maps, and Chart.js analytics.

## Features
- Registration + login (email uniqueness enforced in registration)
- Announcements with photos, filters, and status
- Map view with markers by category
- Comments (authenticated only)
- Basic 1-to-1 chat (refresh-based)
- District analytics endpoint and bar chart

## Setup
1. Create a virtual environment and install dependencies.
2. Configure environment variables for PostgreSQL.
3. Run migrations and start the server.

### Environment variables
```
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=true
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
DB_ENGINE=django.db.backends.postgresql
DB_NAME=catlx
DB_USER=catlx
DB_PASSWORD=catlx
DB_HOST=localhost
DB_PORT=5432
```

## Running
```
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Docs
- Schema: `docs/schema.md`
- Structure: `docs/structure.md`