from rest_framework import serializers
from .models import Restaurant, Category

class CategorySerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True)

    class Meta:
        model = Category
        fields = ['id', 'name', 'image']

class RestaurantSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True, required=False)
    menu_item_names = serializers.SerializerMethodField()

    class Meta:
        model = Restaurant
        fields = ['id', 'name', 'slug', 'location', 'description', 'image', 'rating', 'delivery_time', 'cuisines', 'offer', 'capacity', 'opening_time', 'closing_time', 'home_delivery', 'veg_non_veg', 'cost_for_two', 'is_active', 'latitude', 'longitude', 'menu_item_names']

    def get_menu_item_names(self, obj):
        return list(obj.menuitem_set.filter(is_approved=True).values_list('name', flat=True))

from .models import Review, Booking

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
    restaurant_name = serializers.ReadOnlyField(source='restaurant.name')

    class Meta:
        model = Booking
        fields = ['id', 'restaurant', 'restaurant_name', 'customer_name', 'email', 'phone', 'date', 'time', 'guests', 'status', 'created_at']

    def validate(self, data):
        import datetime

        # 1. Date Validation: Must be today or in the future
        if data['date'] < datetime.date.today():
            raise serializers.ValidationError({"date": "Booking date cannot be in the past."})

        # 2. Time Validation: Must be within restaurant opening hours
        restaurant = data['restaurant']
        if restaurant.opening_time and restaurant.closing_time:
            booking_time = data['time']
            if not (restaurant.opening_time <= booking_time <= restaurant.closing_time):
                raise serializers.ValidationError({
                    "time": f"Booking time must be between {restaurant.opening_time.strftime('%I:%M %p')} and {restaurant.closing_time.strftime('%I:%M %p')}."
                })
        
        return data
