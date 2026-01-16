import os
import sys
import django

sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')

django.setup()

from restaurants.models import Restaurant

for r in Restaurant.objects.all():
    print(f"Name: {r.name}, Open: {r.opening_time}, Close: {r.closing_time}")
