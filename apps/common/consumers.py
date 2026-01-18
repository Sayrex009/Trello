# chat/consumers.py
import json
from channels.db import database_sync_to_async
from .models import Notification
from channels.generic.websocket import AsyncWebsocketConsumer


class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = "notifications"
        self.room_group_name = f"user_{self.room_name}"

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )


        await self.accept()
        count = await database_sync_to_async(
            Notification.objects.filter(is_read=False).count
        )()
        await self.receive(json.dumps({"unread_messages": count}))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['unread_messages']

        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'send_notification',
                'unread_messages': message
            }
        )

    async def send_notification(self, event):
        message = event['unread_messages']

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'unread_messages': message
        }))
