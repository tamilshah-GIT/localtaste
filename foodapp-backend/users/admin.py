from django.contrib import admin
from .models import UserProfile

from .models import UserProfile, Customer, RestaurantOwner

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'is_owner')

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'phone')
    search_fields = ('user__username', 'user__email', 'phone')
    
    def username(self, obj):
        return obj.user.username
    def email(self, obj):
        return obj.user.email

class RestaurantOwnerAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'phone', 'restaurant_name', 'is_approved')
    search_fields = ('user__username', 'user__email', 'phone')
    actions = ['approve_restaurants', 'reject_restaurants']

    def username(self, obj):
        return obj.user.username
    def email(self, obj):
        return obj.user.email
    
    def restaurant_name(self, obj):
        # Fetch the first associated restaurant
        restaurant = obj.restaurants.first()
        return restaurant.name if restaurant else '-'
    
    def is_approved(self, obj):
        restaurant = obj.restaurants.first()
        return restaurant.is_approved if restaurant else False
    is_approved.boolean = True
    is_approved.short_description = 'Approved'

    def approve_restaurants(self, request, queryset):
        count = 0
        for owner in queryset:
            restaurant = owner.restaurants.first()
            if restaurant:
                restaurant.is_approved = True
                restaurant.save()
                count += 1
        self.message_user(request, f"{count} restaurants approved.")
    approve_restaurants.short_description = "Approve selected restaurants"

    def reject_restaurants(self, request, queryset):
        count = 0
        for owner in queryset:
            restaurant = owner.restaurants.first()
            if restaurant:
                restaurant.is_approved = False
                restaurant.save()
                count += 1
        self.message_user(request, f"{count} restaurants rejected.")
    reject_restaurants.short_description = "Reject selected restaurants"

admin.site.register(UserProfile, UserProfileAdmin)
admin.site.register(Customer, CustomerAdmin)
admin.site.register(RestaurantOwner, RestaurantOwnerAdmin)

# Refine standard User admin to show only Staff/Admins
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin

admin.site.unregister(User)

class CustomUserAdmin(UserAdmin):
    def get_queryset(self, request):
        return super().get_queryset(request).filter(is_staff=True)

admin.site.register(User, CustomUserAdmin)
