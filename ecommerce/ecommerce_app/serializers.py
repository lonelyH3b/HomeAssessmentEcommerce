from rest_framework import serializers
from django.contrib.auth.models import User
from .models import *
# from .models import Post

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user
    


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "sku",
            "description",
            "price",
            "stock",
            "status",
            "timestamp",
        )
        read_only_fields = ("id", "timestamp")


class OrderItemSerializer(serializers.ModelSerializer):
    product_id = serializers.IntegerField(write_only=True)
    product_name = serializers.CharField(
        source="product.name", read_only=True
    )

    class Meta:
        model = OrderItem
        fields = (
            "product_id",
            "product_name",
            "quantity",
            "price",
            "subtotal",
        )
        read_only_fields = ("price", "subtotal")

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = (
            "id",
            "status",
            "total_amount",
            "items",
            "timestamp",
        )
        read_only_fields = (
            "id",
            "status",
            "total_amount",
            "timestamp",
        )

