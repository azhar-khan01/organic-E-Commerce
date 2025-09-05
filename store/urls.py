from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import *



urlpatterns = [
    path('register/',register_user),
    path('login/',login_user),
    # path('Category_list/',Category_list),
    # path('Category_add/',Category_add),

    # Category
    path('categories/', category_list, name='category_list'),  # List all categories
    path('categories/create/', category_create, name='category_create'),  # Create a new category
    path('categories/<int:pk>/', category_detail, name='category_detail'),  # Get a category by ID
    path('categories/<int:pk>/update/', category_update, name='category_update'),  # Update a category
    path('categories/<int:pk>/delete/', category_delete, name='category_delete'),  # Delete a category

    # path('product_list/',Product_list),
    # path('product_add/',product_add),

    # Products
    path('products/', Product_list, name='product-list'),  # GET: List all products
    path('products/add/',product_add, name='product-add'),  # POST: Add new product
    path('products/<int:pk>/update/',product_update, name='product-update'),  # PUT: Update a product by ID
    path('products/<int:pk>/delete/', product_delete, name='product-delete'),  # DELETE: Delete a product by ID


    # Cart
    path('cart/', get_cart, name='get_cart'),
    path('cart/add/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:item_id>/', update_cart_item, name='update_cart_item'),
    
    # Wishlist
    path('wishlist/', view_wishlist, name='view_wishlist'),
    path('wishlist/add/', add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:item_id>/',remove_from_wishlist, name='remove_from_wishlist'),

    # Favorites
    path('favorites/', view_favorites, name='view_favorites'),
    path('favorites/add/', add_to_favorites, name='add_to_favorites'),
    path('favorites/remove/<int:product_id>/', remove_from_favorites, name='remove_from_favorites'),

    # Shipping
    path('shipping/address/add/', add_shipping_address, name='add_shipping_address'),
    path('shipping/address/', get_shipping_addresses, name='get_shipping_addresses'),
    path('shipping/create/', create_shipping, name='create_shipping'),
    path('shipping/', list_shipping, name='list_shipping'),
    path('shipping/<int:pk>/update/', update_shipping_status, name='update_shipping_status'),

    # Delivery
    path('delivery/create/', create_delivery, name='create_delivery'),
    path('delivery/', list_user_deliveries, name='list_user_deliveries'),
    path('delivery/<int:pk>/', delivery_detail, name='delivery_detail'),
    path('delivery/<int:pk>/status/', update_delivery_status, name='update_delivery_status'),

    # Order
    path('orders/create/', create_order, name='create_order'),
    path('orders/', list_user_orders, name='list_user_orders'),
    path('orders/<int:pk>/', order_detail, name='order_detail'),
    path('orders/<int:pk>/status/', update_order_status, name='update_order_status'),

    path('checkout/', checkout),


]