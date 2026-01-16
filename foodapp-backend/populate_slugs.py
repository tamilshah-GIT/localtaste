import os
import django
from django.utils.text import slugify

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant

def populate_slugs():
    restaurants = Restaurant.objects.all()
    for rest in restaurants:
        if not rest.slug:
            base_slug = slugify(rest.name)
            slug = base_slug
            counter = 1
            while Restaurant.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            rest.slug = slug
            rest.save()
            print(f"Updated {rest.name} -> {rest.slug}")
        else:
            print(f"Skipping {rest.name}, already has slug {rest.slug}")

if __name__ == '__main__':
    populate_slugs()
