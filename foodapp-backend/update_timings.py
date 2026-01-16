import os
import sys
import django
from datetime import time

sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')

django.setup()

from restaurants.models import Restaurant

restaurants = Restaurant.objects.all()
for r in restaurants:
    r.opening_time = time(10, 0) # 10:00 AM
    r.closing_time = time(22, 0) # 10:00 PM
    r.save()
    print(f"Updated {r.name}: 10:00 AM - 10:00 PM")
