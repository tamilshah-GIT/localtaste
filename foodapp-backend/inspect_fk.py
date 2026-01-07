import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

def inspect_columns():
    with connection.cursor() as cursor:
        print("--- Inspection ---")
        cursor.execute("DESCRIBE users_userprofile")
        print("users_userprofile:")
        for row in cursor.fetchall():
            if row[0] == 'id':
                print(f"  {row}")

        cursor.execute("DESCRIBE restaurants_restaurant")
        print("restaurants_restaurant:")
        for row in cursor.fetchall():
            if row[0] == 'owner_id':
                print(f"  {row}")

        print("--- End Inspection ---")

if __name__ == "__main__":
    inspect_columns()
