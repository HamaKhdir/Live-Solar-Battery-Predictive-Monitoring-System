from django.urls import path
from .views import BatteryListAPIView

urlpatterns = [
    path('api/batteries/', BatteryListAPIView.as_view(), name='battery-list'),
]