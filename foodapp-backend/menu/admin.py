from django.contrib import admin
from .models import MenuItem

def approve_items(modeladmin, request, queryset):
    queryset.update(is_approved=True)
approve_items.short_description = "Approve selected menu items"

def unapprove_items(modeladmin, request, queryset):
    queryset.update(is_approved=False)
unapprove_items.short_description = "Unapprove selected menu items"

from django.utils.html import mark_safe

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('list_image_preview', 'name', 'restaurant', 'description', 'price', 'is_available', 'is_approved')
    list_filter = ('is_approved', 'is_available', 'restaurant')
    search_fields = ('name', 'description', 'restaurant__name')
    list_editable = ('is_approved',)
    actions = [approve_items, unapprove_items]
    readonly_fields = ('image_preview',)

    def list_image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="50" height="50" style="object-fit:cover; border-radius: 4px;" />')
        return "-"
    list_image_preview.short_description = 'Image'

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="200" style="object-fit:cover; border-radius: 8px;" />')
        return "-"
    image_preview.short_description = 'Image Preview'

    def has_module_permission(self, request):
        # Hide from main index, but allow access via foreign key links
        return False
