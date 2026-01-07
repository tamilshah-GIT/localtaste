
import os
import django
from django.core.files import File

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from django.contrib.auth.models import User
from users.models import UserProfile
from restaurants.models import Restaurant, Category
from menu.models import MenuItem

def create_sample_data():
    username = 'sample_owner'
    password = 'password123'
    email = 'owner@example.com'

    if User.objects.filter(username=username).exists():
        user = User.objects.get(username=username)
    else:
        user = User.objects.create_user(username=username, email=email, password=password)
        user.first_name = "Sample"
        user.last_name = "Owner"
        user.save()
        print(f"Created user: {username}")

    profile, created = UserProfile.objects.get_or_create(user=user)
    profile.is_owner = True
    profile.save()

    category, created = Category.objects.get_or_create(name='Main Course')

    restaurant_name = "The Gourmet Spot"
    restaurant, created = Restaurant.objects.get_or_create(
        name=restaurant_name,
        owner=profile,
        defaults={
            "location": "123 Food Street, Flavor Town",
            "description": "A sample restaurant demonstrating the owner dashboard features.",
            "rating": 4.5,
            "delivery_time": "30-40 min",
            "cuisines": "Italian, Continental",
            "offer": "20% OFF",
            "opening_time": "10:00:00",
            "closing_time": "22:00:00",
            "home_delivery": True,
            "veg_non_veg": 'both',
            "is_active": True,
            "is_approved": True
        }
    )
    if created:
        print(f"Created Restaurant: {restaurant_name}")
        # Assign image
        image_path = os.path.join('media', 'restaurants', 'sample_resto.png')
        if os.path.exists(image_path):
             # We can just set the path relative to media root
             restaurant.image = 'restaurants/sample_resto.png'
             restaurant.save()
             print("Assigned restaurant image.")
    else:
        print(f"Restaurant {restaurant_name} already exists. Updating image...")
        image_path = os.path.join('media', 'restaurants', 'sample_resto.png')
        if os.path.exists(image_path):
             restaurant.image = 'restaurants/sample_resto.png'
             restaurant.save()

    items = [
        {
            "name": "Grilled Chicken Pasta",
            "description": "Delicious pasta with grilled chicken and white sauce.",
            "price": 12.99,
            "category": "Main Course",
            "image_path": "menu/sample_pasta.png"
        },
        {
            "name": "Margherita Pizza",
            "description": "Classic cheese pizza with fresh basil.",
            "price": 9.99,
            "category": "Main Course",
            "image_path": None
        }
    ]

    for item_data in items:
        # Check if exists
        item, item_created = MenuItem.objects.get_or_create(
            restaurant=restaurant,
            name=item_data["name"],
            defaults={
                "description": item_data["description"],
                "price": item_data["price"],
                "category": item_data["category"],
                "is_available": True
            }
        )
        if item_created:
            print(f"Created Menu Item: {item_data['name']}")
        
        if item_data.get('image_path'):
             full_path = os.path.join('media', item_data['image_path'])
             if os.path.exists(full_path):
                  item.image = item_data['image_path']
                  item.save()
                  print(f"Assigned image to {item.name}")

    print("\nSAMPLE DATA UPDATED")
    print("-----------------------------")
    print(f"Username: {username}")
    print(f"Password: {password}")
    print("-----------------------------")

if __name__ == '__main__':
    create_sample_data()
