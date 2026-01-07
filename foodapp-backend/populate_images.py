
import os
import django
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Category, Restaurant

def populate_categories():
    print("Populating Categories...")
    
    # Map of category name to image filename
    categories_data = {
        "Pizza": "pizza.png",
        "Burger": "burger.png",
        "Fast Food": "burger.png", 
        "Italian": "pizza.png",
        "Biryani": "biryani.png",
        "Desserts": "dessert.png",
    }
    
    for name, filename in categories_data.items():
        category, created = Category.objects.get_or_create(name=name)
        
        # Check if we should update image
        image_path = os.path.join('media', 'categories', filename)
        if os.path.exists(image_path):
             # Relative path for DB
             db_path = os.path.join('categories', filename).replace('\\', '/')
             category.image = db_path
             category.save()
             print(f"Updated category '{name}' with image '{filename}'")
        else:
             print(f"Image not found for {name}: {image_path}")

    # Verify all
    print("\nCurrent Categories:")
    for cat in Category.objects.all():
        print(f"- {cat.name}: {cat.image}")

if __name__ == '__main__':
    populate_categories()
