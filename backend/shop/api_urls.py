
from django.urls import path

from .api_views import (
    ProductListAPIView,
    ProductDetailAPIView,
    CategoryListAPIView,
)

urlpatterns = [
    path("products/", ProductListAPIView.as_view(), name="api_products"),
    path("products/<slug:slug>/", ProductDetailAPIView.as_view(), name="api_product_detail"),
    path("categories/", CategoryListAPIView.as_view(), name="api_categories"),
]
