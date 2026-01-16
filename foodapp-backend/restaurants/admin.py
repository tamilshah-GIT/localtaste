from django.contrib import admin
from .models import Restaurant, Category

from menu.models import MenuItem

from django.utils.html import mark_safe, format_html
from django.urls import reverse

class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1
    show_change_link = True
    fields = ('image_preview', 'name', 'is_approved')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="50" height="50" style="object-fit:cover; border-radius: 4px;" />')
        return "-"
    image_preview.short_description = 'Image'

class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'name', 'location', 'rating', 'is_active', 'is_approved', 'view_menu_link')
    search_fields = ('name', 'location')
    inlines = [MenuItemInline]
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="50" height="50" style="object-fit:cover; border-radius: 4px;" />')
        return "-"
    image_preview.short_description = 'Image'

    def view_menu_link(self, obj):
        count = obj.menuitem_set.count()
        url = (
            reverse("admin:menu_menuitem_changelist")
            + f"?restaurant__id__exact={obj.id}"
        )
        return format_html('<a class="button" href="{}">View Menu ({})</a>', url, count)
    view_menu_link.short_description = "Menu"

admin.site.register(Restaurant, RestaurantAdmin)
admin.site.register(Category)
