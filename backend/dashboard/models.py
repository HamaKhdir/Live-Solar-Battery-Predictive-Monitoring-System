from django.db import models
from django.utils import timezone

# ئەم خشتەیە بۆ زانیارییە جێگیرەکانی باترییەکەیە
class Battery(models.Model):
    serial_number = models.CharField(max_length=100, unique=True) # ناسنامەی باترییەکە
    location = models.CharField(max_length=200) # بۆ نموونە: London, Liverpool
    customer_name = models.CharField(max_length=100) # ناوی خاوەنەکەی
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.serial_number} - {self.location}"

# ئەم خشتەیە بۆ ئەو داتایانەیە کە لە ڕێگەی MQTT دێن (مێژووی داتاکان)
class TelemetryData(models.Model):
    battery = models.ForeignKey(Battery, on_delete=models.CASCADE, related_name='telemetry')
    voltage = models.FloatField() # ڤۆڵتییە
    temperature = models.FloatField() # پلەی گەرمی
    timestamp = models.DateTimeField(default=timezone.now) # کاتی گەیشتنی داتاکە

    def __str__(self):
        return f"{self.battery.serial_number} at {self.timestamp}"