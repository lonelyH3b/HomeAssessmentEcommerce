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
    # path('api/exchange-rate/', ExchangeRateView.as_view(), name='exchange_rate'),
    # path('api/subscriptions/', SubscribrionListView.as_view(), name='subscriptions'),
    # path('api/subscribe/', SubscribtionView.as_view(), name='subscribe'),
    # path('api/cancel/', CancelSubscribtionView.as_view(), name='cancel'),
    
]