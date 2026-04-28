from django.conf import settings
from django.http import JsonResponse
from rest_framework.exceptions import ValidationError
import stripe
from .models import *
from .serializers import *
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework import status   

stripe.api_key = settings.STRIPE_SECRET_KEY

class CreateGetProductView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Product.objects.all()

    # def create(self, request, *args, **kwargs):
    #     if request.user.is_staff:
    #         serializer = self.get_serializer(data=request.data)
    #         serializer.is_valid(raise_exception=True)
    #         self.perform_create(serializer)
    #         headers = self.get_success_headers(serializer.data)
    #         return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    #     return Response(
    #     {"error": "You are not authorized to create a product."},
    #     status=status.HTTP_403_FORBIDDEN )
        

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class DeleteUpdateGetProductView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class CreateGetOrderView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]


    # def get_queryset(self):
    #     return Order.objects.filter(user=self.request.user)

    # def perform_create(self, serializer):
    #     try:
    #         serializer.save(user=self.request.user)
    #     except Exception as e:
    #         raise ValidationError({"detail": f"Error creating order: {str(e)}"})

class DeleteUpdateGetOrderView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class CreateGetOrdersItemView(generics.ListCreateAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    # def get_queryset(self):
    #     return OrderItem.objects.filter(user=self.request.user)

    # def perform_create(self, serializer):
    #     try:
    #         serializer.save(user=self.request.user)
    #     except Exception as e:
    #         raise ValidationError({"detail": f"Error creating order: {str(e)}"})

class DeleteUpdateGetOrdersItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

class StripeCheckoutSessionAPIView(generics.GenericAPIView):
    def get(self, request, *args, **kwargs):
        order_id = request.GET.get('order_id')

        if not order_id:
            return JsonResponse({'error': 'order_id is required'}, status=400)

        try:
            order = Order.objects.get(id=order_id)
            order_items = OrderItem.objects.filter(order=order)

            total_price = sum([item.total_price for item in order_items])
            amount_in_paisa = int(total_price * 100)  # Convert to PKR paisa

            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                        'price_data': {
                        'currency': 'pkr',
                        'unit_amount': amount_in_paisa,
                        'product_data': {
                            'name': f'Order #{order.id}',
                        },
                    },
                    'quantity': 1,  # ✅ This line is REQUIRED
                }],
                mode='payment',
                success_url=request.build_absolute_uri('/payment-success/'),
                cancel_url=request.build_absolute_uri('/payment-cancelled/'),
            )
            return JsonResponse({'checkout_url': session.url})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
