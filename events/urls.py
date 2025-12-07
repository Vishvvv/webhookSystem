from django.urls import path
from .views import receive_webhook, list_events, event_detail, replay_event

urlpatterns = [
    path("webhook/", receive_webhook),
    path("list/", list_events),
    path("<event_id>/", event_detail),
    path("<event_id>/replay/", replay_event),
]
