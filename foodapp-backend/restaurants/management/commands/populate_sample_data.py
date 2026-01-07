from django.core.management.base import BaseCommand
from restaurants.models import Category, Restaurant

class Command(BaseCommand):
    help = 'Populate sample categories and restaurants'

    def handle(self, *args, **kwargs):
        # Create categories
        categories_data = [
            {'name': 'Pizza'},
            {'name': 'Burger'},
            {'name': 'Biryani'},
            {'name': 'Sushi'},
            {'name': 'Healthy'},
            {'name': 'Cake'},
            {'name': 'Chinese'},
        ]

        for cat_data in categories_data:
            Category.objects.get_or_create(name=cat_data['name'])

        # Create restaurants
        restaurants_data = [
            {
                'name': 'Burger King',
                'location': 'New York Central',
                'cuisines': 'American, Fast Food',
                'rating': 4.2,
                'delivery_time': '30-35 mins',
                'offer': '50% OFF UPTO $100'
            },
            {
                'name': 'La Piazza',
                'location': 'Little Italy',
                'cuisines': 'Italian, Pizza, Pasta',
                'rating': 4.5,
                'delivery_time': '40-45 mins',
                'offer': 'FREE DELIVERY'
            },
            {
                'name': 'Spice Route',
                'location': 'Midtown',
                'cuisines': 'Indian, Curry',
                'rating': 4.1,
                'delivery_time': '25-30 mins',
                'offer': 'ITEMS AT $5'
            },
            {
                'name': 'Sushi Master',
                'location': 'Upper East Side',
                'cuisines': 'Japanese, Sushi',
                'rating': 4.8,
                'delivery_time': '50-55 mins',
                'offer': '20% OFF'
            },
            {
                'name': 'Green Bowl',
                'location': 'Downtown',
                'cuisines': 'Healthy, Salad',
                'rating': 4.3,
                'delivery_time': '20-25 mins'
            },
            {
                'name': 'The Breakfast Club',
                'location': 'SoHo',
                'cuisines': 'Breakfast, American',
                'rating': 4.6,
                'delivery_time': '35-40 mins',
                'offer': 'FREE ITEM'
            },
            {
                'name': 'Taco Bell',
                'location': 'Times Square',
                'cuisines': 'Mexican, Fast Food',
                'rating': 4.0,
                'delivery_time': '25-30 mins'
            },
            {
                'name': 'Dunkin\'',
                'location': 'Brooklyn',
                'cuisines': 'Dessert, Coffee',
                'rating': 4.4,
                'delivery_time': '15-20 mins'
            },
        ]

        for rest_data in restaurants_data:
            Restaurant.objects.get_or_create(
                name=rest_data['name'],
                defaults=rest_data
            )

        self.stdout.write(self.style.SUCCESS('Sample data populated successfully'))