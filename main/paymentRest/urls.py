from django.urls import path
from .views import *

urlpatterns = [
    path('products/', CreateGetProductView.as_view()),
    path('product/<int:pk>/', DeleteUpdateGetProductView.as_view()),
    path('orders/', CreateGetOrderView.as_view()),
    path('orders/<int:pk>/', DeleteUpdateGetOrderView.as_view()),
    path('orderitems/', CreateGetOrdersItemView.as_view()),
    path('orderitems/<int:pk>/', DeleteUpdateGetOrdersItemView.as_view()),

    path('api/create-checkout-session/', StripeCheckoutSessionAPIView.as_view(), name='create-checkout-session'),
]