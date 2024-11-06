import os

from django.core.wsgi import get_wsgi_application

import utils.transport
import utils.session
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "qsts3.settings")

app = get_wsgi_application()
