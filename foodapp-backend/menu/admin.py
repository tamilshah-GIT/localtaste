from django.contrib import admin
from .models import MenuItem

def approve_items(modeladmin, request, queryset):
    queryset.update(is_approved=True)
approve_items.short_description = "Approve selected menu items"

def unapprove_items(modeladmin, request, queryset):
    queryset.update(is_approved=False)
unapprove_items.short_description = "Unapprove selected menu items"

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'description', 'price', 'is_available', 'is_approved')
    list_filter = ('is_approved', 'is_available', 'restaurant')
    search_fields = ('name', 'description', 'restaurant__name')
    list_editable = ('is_approved',)
    actions = [approve_items, unapprove_items]
