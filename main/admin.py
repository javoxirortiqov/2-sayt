from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'stock', 'image_preview', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('image_preview_large',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:50px; height:50px; object-fit:cover; border-radius:5px;" />', obj.image.url)
        return "—"
    image_preview.short_description = "Rasm"

    def image_preview_large(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:250px; border-radius:8px;" />', obj.image.url)
        return "Rasm yuklanmagan"
    image_preview_large.short_description = "Ko'rinishi"


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'quantity')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('full_name', 'phone', 'address')
    inlines = [OrderItemInline]
    list_editable = ('status',)