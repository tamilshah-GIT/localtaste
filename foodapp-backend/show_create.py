import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

def show_create():
    with connection.cursor() as cursor:
        cursor.execute("SHOW CREATE TABLE users_userprofile")
        print("--- Create users_userprofile ---")
        print(cursor.fetchone()[1])
        
        cursor.execute("SHOW CREATE TABLE restaurants_restaurant")
        print("--- Create restaurants_restaurant ---")
        print(cursor.fetchone()[1])

if __name__ == "__main__":
    show_create()
