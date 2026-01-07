import os
import django
import sys

# Setup Django environment
sys.path.append('d:/uncle assignment/Food app/03.01.2026/newtesting/testing/foodapp-backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant

def inspect_restaurants():
    print(f"{'ID':<5} {'Name':<30} {'Is Active':<10} {'Is Approved':<12} {'Owner':<20}")
    print("-" * 80)
    for r in Restaurant.objects.all():
        is_active = getattr(r, 'is_active', 'N/A')
        is_approved = getattr(r, 'is_approved', 'N/A')
        owner = r.owner.user.username if r.owner and r.owner.user else 'No Owner'
        print(f"{r.id:<5} {r.name:<30} {str(is_active):<10} {str(is_approved):<12} {owner:<20}")

if __name__ == '__main__':
    inspect_restaurants()
