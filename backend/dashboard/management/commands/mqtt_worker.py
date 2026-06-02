import os
import json
import paho.mqtt.client as mqtt
from django.core.management.base import BaseCommand
from dashboard.models import Battery, TelemetryData
from dotenv import load_dotenv

# --- ئەمانە بۆ سۆکێتەکە زیاد کراون ---
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
# ----------------------------------

load_dotenv()

class Command(BaseCommand):
    help = 'Connects to MQTT broker and saves telemetry data'

    def handle(self, *args, **options):
        broker_address = os.getenv("MQTT_BROKER", "localhost")
        port = int(os.getenv("MQTT_PORT", 1883))
        topic = os.getenv("MQTT_TOPIC", "batteries/+/telemetry")

        client = mqtt.Client()

        def on_connect(client, userdata, flags, rc):
            self.stdout.write(self.style.SUCCESS(f"Connected to {broker_address}"))
            client.subscribe(topic)

        def on_message(client, userdata, msg):
            try:
                data = json.loads(msg.payload.decode())
                battery_id = data.get('battery_id')
                voltage = data.get('voltage')
                temperature = data.get('temperature')

                # ١. پاشەکەوتکردن لە داتابەیس
                battery, created = Battery.objects.get_or_create(serial_number=battery_id)
                TelemetryData.objects.create(
                    battery=battery,
                    voltage=voltage,
                    temperature=temperature
                )

                # ٢. ناردنی داتاکە بۆ سۆکێت (ئەم بەشەت نەمابوو)
                channel_layer = get_channel_layer()
                async_to_sync(channel_layer.group_send)(
                    "battery_updates",  # دەبێت هەمان ناوی ناو consumers.py بێت
                    {
                        "type": "send_battery_data",
                        "data": {
                            "serial_number": battery_id,
                            "voltage": float(voltage),
                            "temperature": float(temperature),
                        }
                    }
                )
                
                self.stdout.write(self.style.SUCCESS(f"Data saved & Sent to Socket for {battery_id}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {str(e)}"))

        client.on_connect = on_connect
        client.on_message = on_message

        # --- SSL/TLS SETTINGS (ئەگەر کۆمپانیا داوای کرد) ---
        # client.tls_set(ca_certs="path/to/ca.crt", certfile="path/to/client.crt", keyfile="path/to/client.key")
        # client.tls_insecure_set(False)
        # -----------------------------------------------


        client.connect(broker_address, port, 60)
        client.loop_forever()