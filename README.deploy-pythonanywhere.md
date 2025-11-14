# Deploying to PythonAnywhere (quick guide)

This guide walks you through getting your Django + DRF app running on PythonAnywhere's free tier.

Summary
- Good for testing and demos — no credit card usually required.
- Free tier has limits (sleeping apps, limited CPU, disk); it's fine for demos and testing.

Steps

1) Push your repo to GitHub (or have the project files available locally)

  - If your code isn't in a git remote yet, create a repository on GitHub and push your current folder:

```bash
git init
git add .
git commit -m "initial"
git remote add origin git@github.com:YOUR_USER/YOUR_REPO.git
git push -u origin main
```

2) Create a PythonAnywhere account and open a Bash console

  - Sign up at https://www.pythonanywhere.com
  - On the dashboard, open a **Bash** console.

3) Clone your repo on PythonAnywhere

```bash
cd ~
git clone https://github.com/YOUR_USER/YOUR_REPO.git workout
cd workout
```

4) Create/activate a virtualenv on PythonAnywhere

- Check which Python versions are available in the console (`python3.11 --version`, `python3.10 --version`).
- Create a venv (example using 3.11):

```bash
python3.11 -m venv ~/virtualenvs/workout-venv
source ~/virtualenvs/workout-venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

5) Configure the Web app on PythonAnywhere

  - Go to the **Web** tab and click **Add a new web app**.
  - Choose **Manual configuration** and the same Python version you used for the virtualenv (e.g. 3.11).
  - Set the **Source code** directory to `/home/<your-username>/workout`.
  - Set the **Virtualenv** path to `/home/<your-username>/virtualenvs/workout-venv` (use the path you created).

6) Edit the WSGI configuration

  - On the **Web** tab click the link to the WSGI configuration file (it appears in the Web tab as a path).
  - Replace the contents with code like the example in `pythonanywhere_wsgi_example.py` (provided in the repo). Example:

```python
import os
import sys
from django.core.wsgi import get_wsgi_application

# add your project directory to the sys.path
project_home = '/home/<your-username>/workout'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# set environment variable for settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')

application = get_wsgi_application()
```

7) Configure environment variables (recommended)

  - In the **Web** tab, under **Environment variables**, add:
    - `DJANGO_SECRET_KEY` (set a strong secret)
    - `DJANGO_DEBUG` = `False`
    - `DJANGO_ALLOWED_HOSTS` = `your-username.pythonanywhere.com`
    - (Optional) `DATABASE_URL` if you want to use an external DB

  - Alternatively, you can keep `DJANGO_DEBUG=True` for testing but never in production.

8) Static files

  - In the **Web** tab, find the **Static files** section.
  - Add a mapping: URL `/static/` -> Directory `/home/<your-username>/workout/static`.
  - Run collectstatic from the Bash console:

```bash
source ~/virtualenvs/workout-venv/bin/activate
python manage.py collectstatic --noinput
```

9) Migrate and create a superuser

```bash
source ~/virtualenvs/workout-venv/bin/activate
python manage.py migrate
python manage.py createsuperuser
```

10) Reload the web app

  - On the **Web** tab, click **Reload** to restart your web app. Visit `https://<your-username>.pythonanywhere.com/`.

Notes and troubleshooting
- If you see import errors, check that the **Virtualenv** path is correct and that you installed dependencies inside it.
- If static files 404, verify the Static files mapping and that `collectstatic` populated the `static` folder.
- SQLite is fine on PythonAnywhere free tier for small apps. For production, use PostgreSQL or another managed DB.
- Free accounts have limited CPU and may sleep when idle; consider upgrading when you need always-on performance.

Advanced: using GitHub automatic pulls
- You can set up a small post-receive or use webhooks and a small webhook endpoint, but the simplest is to pull from the Bash console after pushing to GitHub:

```bash
cd ~/workout
git pull origin main
source ~/virtualenvs/workout-venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
# then reload the web app from the Web tab
```

If you'd like, I can:
- Provide a ready-to-copy WSGI file in the repo (done: `pythonanywhere_wsgi_example.py`).
- Prepare a short script to run the deploy steps automatically on PythonAnywhere.
- Create instructions for hosting static frontend on GitHub Pages and API on PythonAnywhere.
