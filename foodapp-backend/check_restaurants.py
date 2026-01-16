import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant

print("Listing all restaurants:")
for r in Restaurant.objects.all():
    print(f"Name: {r.name}")
    print(f"  Slug: {r.slug}")
    print(f"  Opening Time: {r.opening_time}")
    print(f"  Closing Time: {r.closing_time}")
    print(f"  Image: {r.image}")
    print("-" * 20)
