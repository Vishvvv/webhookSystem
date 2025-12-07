from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from integrations.models import Integration
from .models import Event
from .serializers import EventSerializer
from .tasks import deliver_event
import json

@csrf_exempt
@api_view(["POST"])
@permission_classes([AllowAny])
def receive_webhook(request):
    api_key = request.headers.get("x-api-key")

    if not api_key:
        return Response({"error": "Missing API key"}, status=401)

    try:
        integ = Integration.objects.get(api_key=api_key)
    except Integration.DoesNotExist:
        return Response({"error": "Invalid API key"}, status=403)

    payload = json.loads(request.body)

    event = Event.objects.create(
        integration=integ,
        payload=payload
    )

    deliver_event.delay(str(event.id))

    return Response({"event_id": str(event.id)})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def list_events(request):
    events = Event.objects.all().order_by("-created_at")
    return Response(EventSerializer(events, many=True).data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def event_detail(request, event_id):
    event = Event.objects.get(id=event_id)
    return Response(EventSerializer(event).data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def replay_event(request, event_id):
    deliver_event.delay(event_id)
    return Response({"message": "Replay started"})
