import requests
from celery import shared_task
from .models import Event, Attempt

@shared_task(bind=True, max_retries=3, default_retry_delay=10)
def deliver_event(self, event_id):
    event = Event.objects.get(id=event_id)
    integration = event.integration

    try:
        response = requests.post(
            integration.target_url,
            json=event.payload,
            timeout=5
        )

        Attempt.objects.create(
            event=event,
            status="success",
            response_body=response.text
        )

        event.status = "SUCCESS"
        event.save()

    except Exception as e:
        Attempt.objects.create(
            event=event,
            status="error",
            response_body=str(e)
        )
 
        if self.request.retries >= 2:  # 3 tries total
            event.status = "FAILED"
            event.save()

        raise self.retry(exc=e)
