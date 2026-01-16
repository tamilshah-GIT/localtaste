import os
import sys
import django

# Add project root to sys.path
sys.path.append(os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')

try:
    django.setup()
    from restaurants.views import RestaurantViewSet, ReviewViewSet, BookingViewSet
    print("SUCCESS: Imports are working correctly.")
except Exception as e:
    print(f"ERROR: {e}")
