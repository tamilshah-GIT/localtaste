import os
import django
import random

# Setup Django Environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant, Category
from menu.models import MenuItem
from users.models import UserProfile

def populate():
    # 1. Get the first owner/restaurant
    # We'll try to find the restaurant associated with 'admin' or just the first one.
    restaurant = Restaurant.objects.first()
    
    if not restaurant:
        print("No restaurant found! Please register a restaurant first.")
        return

    print(f"Adding menu items to: {restaurant.name}")

    # 2. Create Categories if they don't exist
    categories = ['Starters', 'Main Course', 'Desserts', 'Beverages']
    cat_objs = {}
    for cat_name in categories:
        cat, created = Category.objects.get_or_create(name=cat_name)
        cat_objs[cat_name] = cat
        if created:
            print(f"Created category: {cat_name}")

    # ... (Image helper skipped for brevity, logic below)
    
    sample_items = [
            {
                'name': 'Crispy Corn',
                'description': 'Sweet corn kernels fried to perfection with spices.',
                'price': 150.00,
                'category': cat_objs['Starters'],
                'image_color': 'orange'
            },
            {
                'name': 'Paneer Tikka',
                'description': 'Marinated cottage cheese grilled in tandoor.',
                'price': 220.00,
                'category': cat_objs['Starters'],
                'image_color': 'red'
            },
            {
                'name': 'Veg Supreme Pizza',
                'description': 'Loaded with olives, peppers, onions and mozzarella.',
                'price': 350.00,
                'category': cat_objs['Main Course'],
                'image_color': 'yellow'
            },
            {
                'name': 'Chicken Biryani',
                'description': 'Aromatic basmati rice cooked with tender chicken and spices.',
                'price': 280.00,
                'category': cat_objs['Main Course'],
                'image_color': 'brown'
            },
            {
                'name': 'Chocolate Brownie',
                'description': 'Rich chocolate brownie served with vanilla ice cream.',
                'price': 120.00,
                'category': cat_objs['Desserts'],
                'image_color': 'black'
            },
             {
                'name': 'Blue Lagoon',
                'description': 'Refreshing blue curacao mocktail.',
                'price': 90.00,
                'category': cat_objs['Beverages'],
                'image_color': 'blue'
            }
    ]

    for item_data in sample_items:
        if not MenuItem.objects.filter(restaurant=restaurant, name=item_data['name']).exists():
             # Since MenuItem.category is a CharField but frontend uses ID, we save ID
            MenuItem.objects.create(
                restaurant=restaurant,
                category=str(item_data['category'].id), 
                name=item_data['name'],
                description=item_data['description'],
                price=item_data['price'],
                # image='...' # Skipping image generation for simplicity to avoid boilerplate errors, or just leave blank
            )
            print(f"Added item: {item_data['name']}")
        else:
            print(f"Skipping existing item: {item_data['name']}")

    print("Done! menu items populated.")

if __name__ == '__main__':
    populate()
