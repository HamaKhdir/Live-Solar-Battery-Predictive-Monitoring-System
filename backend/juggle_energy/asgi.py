import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack

# گرنگ: لێرەدا Importەکە بکە بۆ ئەوەی دڵنیا بین کە سێرڤەرەکە دەیناسێتەوە
import dashboard.routing 

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'juggle_energy.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            dashboard.routing.websocket_urlpatterns
        )
    ),
})