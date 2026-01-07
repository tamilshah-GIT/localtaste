
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from django.conf import settings
settings.ALLOWED_HOSTS += ['testserver']

from django.contrib.auth.models import User
from rest_framework.test import APIClient
from orders.models import Order, OrderItem
from menu.models import MenuItem
from restaurants.models import Restaurant

def verify_order_creation():
    # 1. Setup User and Data
    user, _ = User.objects.get_or_create(username='test_order_user', defaults={'email': 'test_order@example.com'})
    user.set_password('password123')
    user.save()
    
    # Ensure restaurant and menu item
    restaurant = Restaurant.objects.first()
    if not restaurant:
        print("FAIL: No restaurant found.")
        return
        
    menu_item = MenuItem.objects.filter(restaurant=restaurant).first()
    if not menu_item:
        print("FAIL: No menu item found.")
        return

    client = APIClient()
    client.force_authenticate(user=user)

    # 2. Prepare Order Payload
    payload = {
        'restaurant_id': restaurant.id,
        'total': 500,
        'delivery_address': '123 Test Lane',
        'items': [
            {'id': menu_item.id, 'quantity': 2, 'price': 100}
        ]
    }

    print("Attempting to create order...")
    response = client.post('/api/orders/', payload, format='json')

    if response.status_code == 201:
        print("SUCCESS: Order API returned 201 Created.")
        order_id = response.data['id']
        
        # Verify DB
        order = Order.objects.get(id=order_id)
        if order.restaurant == restaurant and order.total == 500:
            print(f"VERIFIED: Order {order_id} created correctly in DB.")
        else:
            print("FAIL: Order data mismatch.")
            
        # Verify Items
        items = OrderItem.objects.filter(order=order)
        if items.count() == 1 and items.first().menu_item == menu_item:
            print("VERIFIED: Order Items created correctly.")
        else:
            print("FAIL: Order Items mismatch.")
            
    else:
        print(f"FAIL: API returned {response.status_code}")
        print(response.data)

if __name__ == '__main__':
    verify_order_creation()
