from rest_framework import serializers
from .models import Restaurant, Category

class CategorySerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'image']

class RestaurantSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = Restaurant
        fields = ['id', 'name', 'location', 'description', 'image', 'rating', 'delivery_time', 'cuisines', 'offer', 'capacity', 'opening_time', 'closing_time', 'home_delivery', 'veg_non_veg', 'cost_for_two', 'is_active', 'latitude', 'longitude']