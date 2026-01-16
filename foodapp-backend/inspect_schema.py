import os
import sys
import django
from django.db import connection

# Add project root to sys.path
sys.path.append(os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')

try:
    django.setup()
    with connection.cursor() as cursor:
        cursor.execute("DESCRIBE restaurants_restaurant;")
        rows = cursor.fetchall()
        print("Schema for restaurants_restaurant:")
        for row in rows:
            print(row)
except Exception as e:
    print(f"ERROR: {e}")
