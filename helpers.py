from channels.layers import get_channel_layer
from django.utils import timezone
from account.models import User
import logging
from asgiref.sync import sync_to_async
from .models import Notification


# Set up logging
logger = logging.getLogger(__name__)


@sync_to_async(thread_sensitive=False)
def get_user(user_id):
    return User.objects.get(id=user_id)

@sync_to_async(thread_sensitive=False)
def create_notification(user,created_for,title, message, link ):
    return Notification.objects.create(user=user, message=message,created_for=created_for, title=title, link=link)


async def send_notification(user_id,created_for_id, title="", link="", message=""):
    try:
        channel_layer = get_channel_layer()
        channel_name = f"notifications_{created_for_id}"

        # Fetch the user asynchronously
        user = await get_user(user_id)
        created_for = await get_user(created_for_id)

        logger.debug(f"Sending notification to {user.name} with message: {message}")

        # Save notification asynchronously
        notification = await create_notification(user,created_for, title,message, link)

        # Send the message to the WebSocket channel group
        await channel_layer.group_send(
            channel_name,
            {
                "type": 'send_notification',
                'title':title,
                "link": link,
                "message": message,
                "user_name": user.name,
                "user_id": str(created_for),
                "created_at": timezone.now().isoformat(),
                'id':str(notification.id),
                'user_image':str(user.file)
            },
        )

        logger.debug("Notification sent successfully")

    except User.DoesNotExist:
        logger.error(f"User with ID {user_id} does not exist.")
    except Exception as e:
        logger.error(f"Error sending notification: {str(e)}")