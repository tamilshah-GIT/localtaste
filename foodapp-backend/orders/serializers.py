from rest_framework import serializers
from .models import Order, OrderItem
from restaurants.serializers import RestaurantSerializer
from menu.serializers import MenuItemSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    menu_item = MenuItemSerializer(read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'menu_item', 'quantity', 'price']

class OrderSerializer(serializers.ModelSerializer):
    items = serializers.SerializerMethodField()
    restaurant = RestaurantSerializer(read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'restaurant', 'total', 'status', 'created_at', 'delivery_address', 'items']

    def get_items(self, obj):
        items = OrderItem.objects.filter(order=obj)
        return OrderItemSerializer(items, many=True).data

class CreateOrderSerializer(serializers.ModelSerializer):
    items = serializers.ListField(write_only=True)
    restaurant_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Order
        fields = ['id', 'restaurant_id', 'total', 'delivery_address', 'items']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        restaurant_id = validated_data.pop('restaurant_id')
        
        # Create Order
        order = Order.objects.create(restaurant_id=restaurant_id, **validated_data)
        
        # Create Order Items
        for item_data in items_data:
            # item_data expected: {'menu_item_id': 1, 'quantity': 2, 'price': 100}
            menu_item_id = item_data.get('id') # Or menu_item_id depending on frontend
            quantity = item_data.get('quantity')
            price = item_data.get('price')
            
            OrderItem.objects.create(
                order=order,
                menu_item_id=menu_item_id,
                quantity=quantity,
                price=price
            )
        
        return order
