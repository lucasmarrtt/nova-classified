# system/celery.py

from __future__ import absolute_import, unicode_literals
import os
from celery import Celery

# Define o módulo para o Celery usar como configuração
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'system.settings')

app = Celery('system')

# Usando o arquivo de configuração Django para o Celery
app.config_from_object('django.conf:settings', namespace='CELERY')

# Carrega tarefas assíncronas
app.autodiscover_tasks()
