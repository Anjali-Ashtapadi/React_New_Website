from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Cart, CartItem, Order
from .serializers import CartSerializer

class CartAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)

    def post(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)

        item, created = CartItem.objects.get_or_create(
            cart=cart, product_id=product_id
        )
        if not created:
            item.quantity += int(quantity)
        item.save()

        return Response({"message": "Item added to cart"})


class OrderAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        cart = Cart.objects.get(user=request.user)
        total = sum(
            item.product.price * item.quantity for item in cart.items.all()
        )

        order = Order.objects.create(
            user=request.user,
            total_price=total,
            status='Pending'
        )

        cart.items.all().delete()

        return Response({
            "message": "Order placed successfully",
            "order_id": order.id
        })
