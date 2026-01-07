import os
import django
import sys

# Add the project directory to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from django.contrib.auth.models import User
from restaurants.models import Restaurant
from users.models import UserProfile

def inspect_data():
    print("--- Users ---")
    users = User.objects.all()
    if not users:
        print("No users found.")
    for u in users:
        print(f"ID: {u.id}, Username: '{u.username}', First Name: '{u.first_name}', Email: '{u.email}'")
        if hasattr(u, 'userprofile'):
             print(f"  Profile ID: {u.userprofile.id}, Is Owner: {u.userprofile.is_owner}")
        else:
             print("  No Profile")

    print("\n--- Restaurants ---")
    restaurants = Restaurant.objects.all()
    if not restaurants:
        print("No restaurants found.")
    for r in restaurants:
        owner_str = f"Owner Profile ID: {r.owner.id}" if r.owner else "Owner: None"
        print(f"ID: {r.id}, Name: '{r.name}', {owner_str}, Active: {r.is_active}")

if __name__ == "__main__":
    inspect_data()
