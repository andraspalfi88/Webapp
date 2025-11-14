"""Example WSGI file for PythonAnywhere.

Copy the contents into the WSGI config on PythonAnywhere's Web tab and adjust paths.
"""
import os
import sys

project_home = '/home/your-username/workout'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
