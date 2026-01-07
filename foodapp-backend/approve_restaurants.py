import os
import django
import sys

# Setup Django environment
sys.path.append('d:/uncle assignment/Food app/03.01.2026/newtesting/testing/foodapp-backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant

def approve_all_restaurants():
    print("Approving all restaurants...")
    count = Restaurant.objects.all().update(is_approved=True, is_active=True)
    print(f"Updated {count} restaurants to be Approved and Active.")

if __name__ == '__main__':
    approve_all_restaurants()
