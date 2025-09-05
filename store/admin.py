from django.contrib import admin
from .models import *

# Register your models here.

# class prod_admin(admin.ModelAdmin):
#     list_display=['id','name','description']
# admin.site.register(product,prod_admin)
# class Cate_admin(admin.ModelAdmin):
#     list_display=['id','name','description']
# admin.site.register(Category,Cate_admin)
# class cart_admin(admin.ModelAdmin):
#     list_display=['id','user',]
# admin.site.register(Cart,cart_admin)
# class Wish_admin(admin.ModelAdmin):
#     list_display=['id',]
# admin.site.register(Wishlist,Wish_admin)
# class Fav_admin(admin.ModelAdmin):
#     list_display=['id','user','product']
# admin.site.register(Favorite,Fav_admin)




# ---------------------------
# Inline Admins
# ---------------------------

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0

class WishlistItemInline(admin.TabularInline):
    model = WishlistItem
    extra = 0

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


# ---------------------------
# Model Admins
# ---------------------------

@admin.register(product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'description', 'price', 'category']
    search_fields = ['name', 'description']
    list_filter = ['category']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'description', 'created_at']
    search_fields = ['name']

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created_at']
    inlines = [CartItemInline]

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created_at']
    inlines = [WishlistItemInline]

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'product', 'added_at']
    search_fields = ['user__username', 'product__name']

@admin.register(ShippingAddress)
class ShippingAddressAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name', 'city', 'state', 'country', 'is_default']
    search_fields = ['full_name', 'city', 'state']
    list_filter = ['country', 'state']

@admin.register(ShippingMethod)
class ShippingMethodAdmin(admin.ModelAdmin):
    list_display = ['name', 'cost', 'estimated_days']
    search_fields = ['name']

@admin.register(Shipping)
class ShippingAdmin(admin.ModelAdmin):
    list_display = ['user', 'address', 'method', 'status', 'tracking_number', 'created_at']
    search_fields = ['user__username', 'tracking_number']
    list_filter = ['status']

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ['user', 'address', 'status', 'created_at', 'updated_at']
    list_filter = ['status']
    search_fields = ['user__username']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'total_price', 'status', 'is_paid', 'created_at']
    list_filter = ['status', 'is_paid']
    search_fields = ['user__username']
    inlines = [OrderItemInline]

# Optional: Register OrderItem separately if you want to manage it independently
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product', 'quantity', 'price']
    search_fields = ['product__name', 'order__id']

