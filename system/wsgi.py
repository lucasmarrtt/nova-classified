import os

from django.core.wsgi import get_wsgi_application

# Dj Static 
from dj_static import Cling, MediaCling 

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'system.settings')

application = Cling(MediaCling(get_wsgi_application()))


