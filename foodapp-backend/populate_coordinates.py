
import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant

def populate_coordinates():
    # Singapore bounds roughly: 1.25 to 1.45 Lat, 103.6 to 104.0 Long
    restaurants = Restaurant.objects.all()
    count = 0
    for r in restaurants:
        if r.latitude == 1.3521 and r.longitude == 103.8198: # Check for default
            # Add some randomness around center
            lat_offset = random.uniform(-0.05, 0.05)
            lng_offset = random.uniform(-0.1, 0.1)
            r.latitude = 1.3521 + lat_offset
            r.longitude = 103.8198 + lng_offset
            r.save()
            count += 1
            print(f"Updated {r.name} to {r.latitude}, {r.longitude}")
    
    print(f"Successfully populated coordinates for {count} restaurants.")

if __name__ == '__main__':
    populate_coordinates()
