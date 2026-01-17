from django.urls import path
from .views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', TokenObtainPairView.as_view(), name='login'),
    path('api/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/allproducts/', ProductListCreateAPIView.as_view(), name='product_list'),
    path("api/products/<int:pk>/", ProductDetailAPIView.as_view(),name='product_details'),
    path("api/orders/", OrderListAPIView.as_view(),name='orders'),
    path("api/orders/create/", OrderCreateAPIView.as_view(),name='create_order'),
    path("api/orders/<int:pk>/", OrderDetailAPIView.as_view(),name='view_order'),
]