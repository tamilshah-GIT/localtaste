from rest_framework import serializers
from .models import MenuItem

class MenuItemSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True)
    restaurant_name = serializers.ReadOnlyField(source='restaurant.name')
    restaurant_slug = serializers.ReadOnlyField(source='restaurant.slug')

    class Meta:
        model = MenuItem
        fields = ['id', 'restaurant', 'restaurant_name', 'restaurant_slug', 'name', 'description', 'price', 'image', 'category', 'is_available']