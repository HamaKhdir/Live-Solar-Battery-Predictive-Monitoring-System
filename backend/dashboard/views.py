from rest_framework import generics
from .models import Battery
from .serializers import BatterySerializer

class BatteryListAPIView(generics.ListAPIView):
    queryset = Battery.objects.all()
    serializer_class = BatterySerializer