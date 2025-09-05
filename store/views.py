from django.shortcuts import render
from rest_framework import viewsets
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view , permission_classes
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from . serializers import *
from .models import *
from django.shortcuts import get_object_or_404

@api_view(['POST'])
def register_user(request):
    serialzer = UserSerializers(data=request.data)
    if serialzer.is_valid():
        serialzer.save()
        return Response(serialzer.data,status=status.HTTP_201_CREATED)
    return Response(serialzer.errors , status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username,password=password)
    if user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token':token.key},status=status.HTTP_200_ok)
    return Response({'error':'Invalid Credentials'},status=status.HTTP_401_UNAUTHORIZED)


 
# Create a new category
@api_view(['POST'])
# @permission_classes([IsAdminUser])
def category_create(request):
    if request.method == 'POST':
        serializer = CategorySerilizer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# List all categories
@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def category_list(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerilizer(categories, many=True)
        return Response(serializer.data)

# Retrieve a single category by ID
@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def category_detail(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = CategorySerilizer(category)
        return Response(serializer.data)

# Update an existing category by ID
@api_view(['PUT'])
# @permission_classes([IsAdminUser])
def category_update(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'PUT':
        serializer = CategorySerilizer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Delete a category by ID   
@api_view(['DELETE'])
# @permission_classes([IsAdminUser])
def category_delete(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



# @api_view(['GET'])
# def Product_list(request):
#    product_data = product.objects.all()
#    serializer =ProductSerializer(product_data, many=True)
#    return Response(serializer.data)

# @api_view(['POST'])
# def product_add(request):
#     serializer = ProductSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  


# Read (GET) - List all products
@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def Product_list(request):
    product_data = product.objects.all()  # Query all products
    serializer = ProductSerializer(product_data, many=True)  # Serialize data
    return Response(serializer.data)

# Create (POST) - Add a new product
@api_view(['POST'])
# @permission_classes([IsAdminUser])
def product_add(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Update (PUT) - Update an existing product
@api_view(['PUT'])
# @permission_classes([IsAdminUser])
def product_update(request, pk):
    try:
        product_instance = product.objects.get(pk=pk)
    except product.DoesNotExist:
        return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)

    serializer = ProductSerializer(product_instance, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Delete (DELETE) - Delete a product
@api_view(['DELETE'])
# @permission_classes([IsAdminUser])
def product_delete(request, pk):
    try:
        product_instance = product.objects.get(pk=pk)
    except product.DoesNotExist:
        return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)

    product_instance.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


#cart api

# View to get the user's cart
@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def get_cart(request):
    try:
        cart = Cart.objects.get(user=request.user)
    except Cart.DoesNotExist:
        return Response({'detail': 'Cart not found.'}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = CartSerializer(cart)
    return Response(serializer.data)

# View to add a product to the cart
@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def add_to_cart(request):
    product_id = request.data.get('product_id')
    quantity = request.data.get('quantity', 1)

    # Check if the product exists
    product = get_object_or_404(product, id=product_id)

    # Get or create the cart for the user
    cart, created = Cart.objects.get_or_create(user=request.user)

    # Check if the product is already in the cart
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    # If product is already in the cart, just update the quantity
    if not created:
        cart_item.quantity += quantity
        cart_item.save()
        return Response(CartItemSerializer(cart_item).data, status=status.HTTP_200_OK)
    
    # Otherwise, save the new cart item
    cart_item.quantity = quantity
    cart_item.save()

    return Response(CartItemSerializer(cart_item).data, status=status.HTTP_201_CREATED)

# View to remove an item from the cart
@api_view(['DELETE'])
# @permission_classes([IsAuthenticated])
def remove_from_cart(request, item_id):
    try:
        cart_item = CartItem.objects.get(id=item_id, cart__user=request.user)
    except CartItem.DoesNotExist:
        return Response({'detail': 'Cart item not found.'}, status=status.HTTP_404_NOT_FOUND)

    cart_item.delete()
    return Response({'detail': 'Item removed from cart.'}, status=status.HTTP_204_NO_CONTENT)

# View to update the quantity of a product in the cart
@api_view(['PUT'])
# @permission_classes([IsAuthenticated])
def update_cart_item(request, item_id):
    try:
        cart_item = CartItem.objects.get(id=item_id, cart__user=request.user)
    except CartItem.DoesNotExist:
        return Response({'detail': 'Cart item not found.'}, status=status.HTTP_404_NOT_FOUND)
    
    new_quantity = request.data.get('quantity')
    
    if new_quantity is None or new_quantity <= 0:
        return Response({'detail': 'Invalid quantity.'}, status=status.HTTP_400_BAD_REQUEST)
    
    cart_item.quantity = new_quantity
    cart_item.save()

    return Response(CartItemSerializer(cart_item).data, status=status.HTTP_200_OK)

@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def add_to_wishlist(request):
    product_id = request.data.get('product_id')

    # Ensure product exists
    product = get_object_or_404(product, id=product_id)

    # Get or create the wishlist for the user
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)

    # Add the product to the wishlist
    wishlist_item, created = WishlistItem.objects.get_or_create(wishlist=wishlist, product=product)

    if created:
        return Response({"detail": f"{product.name} added to wishlist."}, status=status.HTTP_201_CREATED)
    return Response({"detail": f"{product.name} is already in your wishlist."}, status=status.HTTP_200_OK)
@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def view_wishlist(request):
    try:
        wishlist = Wishlist.objects.get(user=request.user)
    except Wishlist.DoesNotExist:
        return Response({'detail': 'Wishlist not found.'}, status=status.HTTP_404_NOT_FOUND)

    wishlist_items = wishlist.items.all()
    products = [item.product for item in wishlist_items]
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(['DELETE'])
# @permission_classes([IsAuthenticated])
def remove_from_wishlist(request, item_id):
    try:
        wishlist_item = WishlistItem.objects.get(id=item_id, wishlist__user=request.user)
    except WishlistItem.DoesNotExist:
        return Response({'detail': 'Wishlist item not found.'}, status=status.HTTP_404_NOT_FOUND)

    wishlist_item.delete()
    return Response({'detail': 'Item removed from wishlist.'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def add_to_favorites(request):
    product_id = request.data.get('product_id')

    # Ensure product exists
    product = get_object_or_404(product, id=product_id)

    # Add product to favorites
    favorite, created = Favorite.objects.get_or_create(user=request.user, product=product)

    if created:
        return Response({"detail": f"{product.name} added to favorites."}, status=status.HTTP_201_CREATED)
    return Response({"detail": f"{product.name} is already in your favorites."}, status=status.HTTP_200_OK)

@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def view_favorites(request):
    favorites = Favorite.objects.filter(user=request.user)
    products = [favorite.product for favorite in favorites]
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(['DELETE'])
# @permission_classes([IsAuthenticated])
def remove_from_favorites(request, product_id):
    try:
        favorite = Favorite.objects.get(user=request.user, product_id=product_id)
    except Favorite.DoesNotExist:
        return Response({'detail': 'Favorite item not found.'}, status=status.HTTP_404_NOT_FOUND)

    favorite.delete()
    return Response({'detail': 'Item removed from favorites.'}, status=status.HTTP_204_NO_CONTENT)


# views.py

@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def add_shipping_address(request):
    serializer = ShippingAddressSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def get_shipping_addresses(request):
    addresses = ShippingAddress.objects.filter(user=request.user)
    serializer = ShippingAddressSerializer(addresses, many=True)
    return Response(serializer.data)

@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def create_shipping(request):
    serializer = ShippingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def list_shipping(request):
    shipping = Shipping.objects.filter(user=request.user)
    serializer = ShippingSerializer(shipping, many=True)
    return Response(serializer.data)

@api_view(['PUT'])
# @permission_classes([IsAuthenticated])
def update_shipping_status(request, pk):
    shipping = get_object_or_404(Shipping, pk=pk)
    if request.user != shipping.user and not request.user.is_staff:
        return Response({'detail': 'Not authorized.'}, status=status.HTTP_403_FORBIDDEN)
    
    shipping.status = request.data.get('status', shipping.status)
    shipping.tracking_number = request.data.get('tracking_number', shipping.tracking_number)
    shipping.save()

    serializer = ShippingSerializer(shipping)
    return Response(serializer.data)

# views.py

@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def create_delivery(request):
    serializer = DeliverySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def list_user_deliveries(request):
    deliveries = Delivery.objects.filter(user=request.user)
    serializer = DeliverySerializer(deliveries, many=True)
    return Response(serializer.data)

@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def delivery_detail(request, pk):
    delivery = get_object_or_404(Delivery, pk=pk, user=request.user)
    serializer = DeliverySerializer(delivery)
    return Response(serializer.data)

@api_view(['PUT'])
# @permission_classes([IsAuthenticated])
def update_delivery_status(request, pk):
    delivery = get_object_or_404(Delivery, pk=pk)
    
    if not request.user.is_staff and delivery.user != request.user:
        return Response({'detail': 'Not authorized.'}, status=status.HTTP_403_FORBIDDEN)

    new_status = request.data.get('status')
    if new_status not in dict(Delivery.STATUS_CHOICES):
        return Response({'detail': 'Invalid status.'}, status=status.HTTP_400_BAD_REQUEST)

    delivery.status = new_status
    delivery.save()
    serializer = DeliverySerializer(delivery)
    return Response(serializer.data)




@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def create_order(request):
    data = request.data
    items_data = data.get('items')
    if not items_data:
        return Response({'detail': 'No order items provided.'}, status=status.HTTP_400_BAD_REQUEST)


    total_price = 0
    for item in items_data:
        try:
            p = product.objects.get(id=item['product'])
            total_price += p.price * item['quantity']
        except product.DoesNotExist:
            return Response({'detail': f"Product {item['product']} not found."}, status=status.HTTP_400_BAD_REQUEST)

    order = Order.objects.create(
        user=request.user,
        shipping_address_id=data.get('shipping_address'),
        shipping_method_id=data.get('shipping_method'),
        total_price=total_price
    )

    for item in items_data:
        p = product.objects.get(id=item['product'])
        OrderItem.objects.create(
            order=order,
            product=p,
            quantity=item['quantity'],
            price=p.price
        )

    serializer = OrderSerializer(order)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def list_user_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)

@api_view(['GET'])
# @permission_classes([IsAuthenticated])
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    serializer = OrderSerializer(order)
    return Response(serializer.data)

@api_view(['PUT'])
# @permission_classes([IsAuthenticated])
def update_order_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    
    if not request.user.is_staff:
        return Response({'detail': 'Only staff can update order status.'}, status=status.HTTP_403_FORBIDDEN)

    new_status = request.data.get('status')
    if new_status not in dict(Order.STATUS_CHOICES):
        return Response({'detail': 'Invalid status.'}, status=status.HTTP_400_BAD_REQUEST)

    order.status = new_status
    order.save()
    serializer = OrderSerializer(order)
    return Response(serializer.data)

# views.py

@api_view(['POST'])
# @permission_classes([IsAuthenticated])
def checkout(request):
    user = request.user
    data = request.data

    try:
        cart = Cart.objects.get(user=user)
    except Cart.DoesNotExist:
        return Response({'detail': 'Cart is empty or does not exist.'}, status=status.HTTP_400_BAD_REQUEST)

    if not cart.items.exists():
        return Response({'detail': 'Your cart is empty.'}, status=status.HTTP_400_BAD_REQUEST)

    shipping_address_id = data.get('shipping_address')
    shipping_method_id = data.get('shipping_method')

    try:
        shipping_address = ShippingAddress.objects.get(id=shipping_address_id, user=user)
    except ShippingAddress.DoesNotExist:
        return Response({'detail': 'Invalid shipping address.'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        shipping_method = ShippingMethod.objects.get(id=shipping_method_id)
    except ShippingMethod.DoesNotExist:
        return Response({'detail': 'Invalid shipping method.'}, status=status.HTTP_400_BAD_REQUEST)

    # Calculate total
    total = 0
    for item in cart.items.all():
        total += item.product.price * item.quantity
    total += shipping_method.cost

    # Create order
    order = Order.objects.create(
        user=user,
        shipping_address=shipping_address,
        shipping_method=shipping_method,
        total_price=total,
        status='pending'
    )

    # Add items to the order
    for item in cart.items.all():
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    # Clear the cart
    cart.items.all().delete()

    serializer = OrderSerializer(order)
    return Response({
        'detail': 'Checkout complete. Order created.',
        'order': serializer.data
    }, status=status.HTTP_201_CREATED)
