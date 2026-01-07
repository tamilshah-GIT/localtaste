from django.contrib import admin
from .models import Restaurant, Category

from menu.models import MenuItem

class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1

class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'rating', 'is_active', 'is_approved')
    search_fields = ('name', 'location')
    inlines = [MenuItemInline]

admin.site.register(Restaurant, RestaurantAdmin)
admin.site.register(Category)
