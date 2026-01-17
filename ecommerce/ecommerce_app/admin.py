from django.contrib import admin
from django.contrib import admin
from .models import Product, Order, OrderItem, Payment

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "sku",
        "price",
        "stock",
        "status",
        "timestamp",
    )
    list_filter = ("status", "timestamp")
    search_fields = ("name", "sku")
    list_editable = ("price", "stock", "status")
    ordering = ("-timestamp",)

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    autocomplete_fields = ("product",)
    readonly_fields = ("subtotal",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "status",
        "total_amount",
        "timestamp",
    )
    list_filter = ("status", "timestamp")
    search_fields = ("id", "user__username", "user__email")
    ordering = ("-timestamp",)
    inlines = (OrderItemInline,)

    readonly_fields = ("total_amount", "timestamp")

    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "order",
        "provider",
        "transaction_id",
        "status",
        "timestamp",
    )
    list_filter = ("provider", "status", "timestamp")
    search_fields = ("transaction_id", "order__id")
    readonly_fields = ("raw_response", "timestamp")


class OrderItemAdmin(admin.ModelAdmin):
    readonly_fields = (
        "order",
        "product",
        "quantity",
        "price",
        "subtotal",
    )

    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False

admin.site.register(OrderItem, OrderItemAdmin)
