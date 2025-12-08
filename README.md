🚀 Webhook System — Django + Celery + Redis

A complete webhook processing system built using Python Django, Celery, and Redis, featuring integrations, event tracking, retry logic, and an admin dashboard.
This system allows users to create API integrations, send events, track webhook delivery results, and view success or failure logs.

📘 Features

Create multiple Integrations with API keys and target URLs

Webhook event receiver endpoint

Automatic event dispatch to external URLs

Retry mechanism (up to 4 attempts)

Pending → Success / Failed status handling

Celery asynchronous task system

Redis message broker

Django web dashboard

Admin login (default credentials included)

🔐 Login Credentials

To create integrations, log into the web application:

Username: admin
Password: admin

🧩 How Integrations Work

An Integration contains:

Name

API Key

Target URL (where the event should be sent)

When you trigger an event using the API, the system checks the API key, records the event, and sends the event payload to the Target URL.
Delivery attempts happen via Celery, up to 4 retries.

🛠️ How to Create an Integration

Follow these steps:

1️⃣ Login to Web App

Open:

http://127.0.0.1:8000/accounts/login/


Login using:

Username: admin
Password: admin

2️⃣ Go to Integrations Page

Navigate to:

Integrations → Add Integration

3️⃣ Add Integration Details

Fill the fields:

Name: (e.g., My Webhook Integration)

API Key: (e.g., GA-12345)

Target URL:

To get a valid Target URL, go to:
🔗 https://webhook.site

Copy your temporary demo URL (looks like https://webhook.site/xxxxxx)

Paste that into the Target URL field and save.

Your integration is now ready.

🚨 Trigger the Webhook Event

To trigger an event from your system, send a POST request to:

http://localhost:8000/events/webhook/

Request Headers:
[
  { "key": "Content-Type", "value": "application/json" },
  { "key": "x-api-key", "value": "GA-12345" }
]

Request Body:
{
  "event": "demo.test",
  "data": {
    "msg": "hello webhook"
  }
}

📥 API Response

You will receive a response containing a unique Event ID:

{
  "status": "queued",
  "event_id": "xxxxxxxxxxxx"
}

📊 Checking Event Status

After triggering the API:

Go back to the Web App

Navigate to Events

You will see the newly created event with a status of:

Pending

Success

Failed

🔁 Retry Logic (Celery)

If the Target URL is valid, the event will be delivered and marked Success.

If the Target URL is invalid, the system will:

Try sending the event 4 times

After each failure → queued retry

After the 4th attempt:

If still unsuccessful → Status = Failed

Until attempts complete → Status = Pending

This ensures reliable and trackable webhook delivery.

🧰 Project Setup

Follow these steps to run the complete environment.

1️⃣ Install Dependencies

Run:

pip install -r requirements.txt

2️⃣ Start Required Services

Open 3 separate terminals:

Terminal 1 — Run Django Server
python manage.py runserver

Terminal 2 — Run Celery Worker
celery -A webhook_system worker --loglevel=info --pool=solo


webhook_system is your Django project name.
Celery handles webhook processing and retry logic.

Terminal 3 — Run Redis Server
redis-server


Redis is required for Celery to function.
