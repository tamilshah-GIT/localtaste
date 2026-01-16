import os
import sys
import django
from django.db import connection

sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')

try:
    django.setup()
    with connection.cursor() as cursor:
        cursor.execute("DROP TABLE IF EXISTS restaurants_booking;")
        cursor.execute("DROP TABLE IF EXISTS restaurants_review;")
        print("Dropped restaurants_booking and restaurants_review tables.")
except Exception as e:
    print(f"ERROR: {e}")
