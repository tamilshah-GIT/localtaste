import os
import django
import random

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from django.contrib.auth.models import User
from users.models import UserProfile
from restaurants.models import Restaurant, Category
from menu.models import MenuItem

def run():
    print("Starting population script...")

    # Sample Data
    restaurant_names = [
        "Spice Garden", "Burger Hub", "Pasta Palace", "Sushi World", 
        "Taco Fiesta", "Curry House", "Pizza Planet", "Noodle Bar", 
        "The Grill", "Vegan Delights"
    ]
    
    locations = ["Downtown", "Uptown", "Westside", "East Village", "City Center"]
    cuisines_list = ["Indian", "Chinese", "Italian", "Mexican", "Japanese", "American", "Thai", "Mediterranean"]
    
    categories = ["Starters", "Main Course", "Desserts", "Beverages"]
    
    # Ensure categories exist (Category model is less used now but good to have if needed, 
    # though MenuItem uses CharField for category based on my previous view, let's check. 
    # Wait, MenuItem.category is CharField. Category model exists but might be unused. 
    # I will just use string for MenuItem.category as per model definition I saw in step 377)

    for i in range(10):
        username = f"owner_{i+1}"
        email = f"owner{i+1}@example.com"
        password = "testpass123"
        restaurant_name = restaurant_names[i]
        
        # 1. Create User
        user, created = User.objects.get_or_create(username=username, email=email)
        if created:
            user.set_password(password)
            user.save()
            print(f"Created User: {username}")
        else:
            print(f"User {username} already exists")

        # 2. Create/Update Profile (Restaurant Owner)
        profile, created = UserProfile.objects.get_or_create(user=user)
        profile.is_owner = True
        profile.phone = f"98765432{i:02d}"
        profile.save()

        # 3. Create Restaurant
        # Check if restaurant exists for this owner
        if not Restaurant.objects.filter(owner=profile).exists():
            image_path = "restaurants/sample_restaurant.jpg" # Placeholder
            
            rest = Restaurant.objects.create(
                name=restaurant_name,
                location=random.choice(locations),
                description=f"Best {restaurant_name} in town.",
                owner=profile,
                rating=round(random.uniform(3.5, 5.0), 1),
                delivery_time=f"{random.randint(20, 60)} mins",
                cuisines=f"{random.choice(cuisines_list)}, {random.choice(cuisines_list)}",
                cost_for_two=random.choice([300, 500, 800, 1200]),
                offer=f"{random.choice([10, 20, 50])}% OFF",
                is_active=True,
                is_approved=True # Auto approve for samples
            )
            print(f"Created Restaurant: {restaurant_name}")
            
            # 4. Create Menu Items
            for cat in categories:
                for j in range(random.randint(2, 5)): # 2-5 items per category
                    MenuItem.objects.create(
                        restaurant=rest,
                        name=f"{cat} Item {j+1}",
                        description=f"Delicious {cat} item.",
                        price=random.randint(100, 500),
                        category=cat,
                        is_available=True,
                        is_approved=True
                    )
            print(f"  -> Added menu items for {restaurant_name}")
            
        else:
            print(f"Restaurant for {username} already exists.")

    print("Population complete!")

if __name__ == '__main__':
    run()
