from django.urls import path

from .views import NotificationListApiView, MarkAllReadNotifications,MarkReadNotifications


urlpatterns = [
    path("", NotificationListApiView.as_view()),
    path("mark-read-all/", MarkAllReadNotifications.as_view()),
    path("mark-read/", MarkReadNotifications.as_view()),


]
