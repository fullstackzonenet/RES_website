# AGENTS.md — Django & Wagtail Project Context

For the complete, exhaustive guide and architectural specification, see the root [AGENTS.md](../../AGENTS.md).

## Quick Agent Commands (Run from this directory)
```bash
# Python Environment
source ../venv314/bin/activate

# Database Migrations
python manage.py makemigrations
python manage.py migrate

# Data Seeder (Seeds all 12 feature pages, FAQs, About, Partners, Blogs)
python manage.py populate_data

# Admin Superuser
python manage.py createsuperuser

# Local Development Server
python manage.py runserver 0.0.0.0:8000
```
