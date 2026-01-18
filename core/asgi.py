import os
import django
from django.core.asgi import get_asgi_application

# Set the settings module before importing anything else
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from channels.auth import AuthMiddlewareStack
from channels.routing import ProtocolTypeRouter, URLRouter

# IMPORTANT: Choose the correct import based on where your file is:
# If routing.py is in the 'core' folder:
import core.routing 
# If routing.py is in the 'chat' folder, use: import chat.routing

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            core.routing.websocket_urlpatterns
        )
    ),
})