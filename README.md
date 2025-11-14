# Django webapp virtual environment

This folder contains a Python virtual environment and requirements for your Django webapp.

**Quick steps**

- Create the virtual environment (if not already present):

```bash
python3 -m venv .venv
```

- Activate the virtual environment:

```bash
source .venv/bin/activate
```

- Upgrade pip and install requirements:

```bash
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

- Start a new Django project:

```bash
django-admin startproject mysite .
python manage.py migrate
python manage.py runserver
```

Files:

- `requirements.txt` — project dependencies (Django)
- `.venv/` — the virtual environment (created by `python3 -m venv .venv`)

If you want, I can create the `.venv` now and install the packages for you.