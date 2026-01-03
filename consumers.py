from django.utils import timezone
from channels.generic.websocket import AsyncWebsocketConsumer
import json


class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope["user"]
        self.room_name = self.user.id  # Or use user ID
        self.room_group_name = f"notifications_{self.room_name}"
        # Join room group
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)

        await self.accept()

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    # Receive message from WebSocket (for example, to acknowledge or send data back)
    async def receive(self, text_data):
        print("test2")
        text_data_json = json.loads(text_data)
        message = text_data_json["message"]
        type = text_data_json["type"]

        # Send a notification to the group (this is where you send real-time notifications)
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "message": message,
                "user_name": self.user.name,  # User's full name
                "user_id": self.user.id,
                # User's full name
                "title": type,
                "timestamp": timezone.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),  # Current time
            },
        )

    # Receive message from the group (This will be sent to the WebSocket clients)
    async def send_notification(self, event):
        print("working")
        message = event["message"]
        user_name = event["user_name"]
        created_at = event["created_at"]
        type = event["type"]
        title = event['title']
        user_id = event["user_id"]
        id = event['id']
        user_image = event['user_image']
        print(user_image,'checking')
        # Send message to WebSocket
        await self.send(
            text_data=json.dumps(
                {
                    "message": message,
                    "user_name": user_name,
                    "created_at": created_at,
                    "title": title,
                    "user_id": user_id,
                    'read':False,
                    'id':id,
                    'image':user_image
                }
            )
        )
