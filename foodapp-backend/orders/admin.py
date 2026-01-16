from django.contrib import admin
from django.utils.html import format_html
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    can_delete = False
    readonly_fields = ('menu_item', 'quantity', 'price', 'item_total')
    
    def item_total(self, obj):
        return obj.quantity * obj.price
    item_total.short_description = "Total Cost"

    def has_add_permission(self, request, obj=None):
        return False

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'display_items', 'total', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'restaurant')
    search_fields = ('user__username', 'id')
    inlines = [OrderItemInline]

    def display_items(self, obj):
        items = obj.orderitem_set.all()
        html = "<ul>"
        for item in items:
            item_total = item.quantity * item.price
            html += f"<li>{item.menu_item.name} (Qty: {item.quantity}, Unit: ${item.price}, Item Total: ${item_total})</li>"
        html += "</ul>"
        return format_html(html)
    display_items.short_description = "Ordered Items"

    def has_add_permission(self, request):
        return False

class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'menu_item', 'quantity', 'price', 'get_item_total')
    
    def get_item_total(self, obj):
        return obj.quantity * obj.price
    get_item_total.short_description = "Item Total"

    def has_add_permission(self, request):
        return False

admin.site.register(Order, OrderAdmin)
admin.site.register(OrderItem, OrderItemAdmin)
