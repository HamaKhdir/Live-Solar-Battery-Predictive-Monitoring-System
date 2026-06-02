import json
from channels.generic.websocket import AsyncWebsocketConsumer

class BatteryConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = "battery_updates"
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def send_battery_data(self, event):
        data = event['data']
        await self.send(text_data=json.dumps(data))