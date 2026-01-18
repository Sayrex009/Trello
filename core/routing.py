# core/routing.py
from django.urls import re_path
from apps.common import consumers # Point to the correct location

websocket_urlpatterns = [
    # Match the path you were using in your tester
    re_path(r'ws/user-notification/$', consumers.NotificationConsumer.as_asgi()),
]