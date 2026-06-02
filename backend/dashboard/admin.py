from django.contrib import admin
from .models import Battery, TelemetryData

admin.site.register(Battery)
admin.site.register(TelemetryData)
