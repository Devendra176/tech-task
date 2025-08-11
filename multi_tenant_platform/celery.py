import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'multi_tenant_platform.settings')
app = Celery('multi_tenant_platform')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
