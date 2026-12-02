
from rest_framework import serializers
from .models import Category, Product, Review


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
        ]


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "category",
            "price",
            "description",
            "image",
            "stock",
            "is_available",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
        ]


class ReviewSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = Review
        fields = [
            "id",
            "product",
            "username",
            "rating",
            "comment",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "username",
            "created_at",
        ]
