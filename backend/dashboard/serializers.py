from rest_framework import serializers
from .models import Battery, TelemetryData

class TelemetrySerializer(serializers.ModelSerializer):
    class Meta:
        model = TelemetryData
        fields = ['voltage', 'temperature', 'timestamp']

class BatterySerializer(serializers.ModelSerializer):
    # ئەمە وادەکات دوایین داتاکانی باترییەکەش نیشان بدەین
    telemetry = TelemetrySerializer(many=True, read_only=True)

    class Meta:
        model = Battery
        fields = ['id', 'serial_number', 'location', 'customer_name', 'telemetry']