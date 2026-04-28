from rest_framework import serializers
from .models import *

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):  
    class Meta:
        model = Order
        fields = '__all__'

class OrderItemSerializer(serializers.ModelSerializer):

    items = OrderSerializer(read_only=True)
    products = ProductSerializer(read_only=True)
    class Meta:
        model = OrderItem
        fields = '__all__'