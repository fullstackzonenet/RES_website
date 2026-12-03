# Resident E-Services

Please refer to the root documentation files:
- [README.md](../README.md): Full Project Overview, Modules, Setup & Deployment Guide.
- [AGENTS.md](../AGENTS.md): Complete AI Agent Architecture & Runbook.
- [PROJECT_STRUCTURE.md](../PROJECT_STRUCTURE.md): Detailed Codebase & Component Breakdown.

## Quick Launch
```bash
# Activate virtual environment
source venv/bin/activate

# Navigate to Django project root
cd residenteservices

# Apply migrations and seed data
python manage.py migrate
python manage.py populate_data

# Run dev server
python manage.py runserver 0.0.0.0:8000
```
