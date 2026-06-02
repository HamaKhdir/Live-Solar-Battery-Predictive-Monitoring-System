from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    # لە جیاتی as_view() دەبێت بنووسیت as_asgi()
    re_path(r'ws/batteries/$', consumers.BatteryConsumer.as_asgi()),
]