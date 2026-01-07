
import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant

def randomize_costs():
    print("Randomizing costs for restaurants...")
    restaurants = Restaurant.objects.all()
    for r in restaurants:
        r.cost_for_two = random.randint(150, 800)
        # Also randomize delivery time slightly for sort testing
        r.delivery_time = f"{random.randint(20, 60)} mins"
        if r.cost_for_two < 300:
             print(f"Set low cost for {r.name}: {r.cost_for_two}")
        r.save()
    print("Done.")

if __name__ == '__main__':
    randomize_costs()
