
from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer


class ProductListAPIView(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        products = Product.objects.select_related(
            "category"
        ).filter(
            is_available=True,
            stock__gt=0
        )

        query = self.request.query_params.get("q", "").strip()
        category = self.request.query_params.get("category", "").strip()
        sort_by = self.request.query_params.get("sort", "").strip()

        if query:
            products = products.filter(
                name__icontains=query
            ) | products.filter(
                category__name__icontains=query
            )

        if category:
            products = products.filter(
                category__name=category
            )

        if sort_by == "price_low":
            products = products.order_by("price")
        elif sort_by == "price_high":
            products = products.order_by("-price")
        elif sort_by == "name_desc":
            products = products.order_by("-name")
        else:
            products = products.order_by("name")

        return products


class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.select_related("category")
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"


class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.order_by("name")
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
