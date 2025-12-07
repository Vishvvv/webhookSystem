from integrations.models import Integration

def run():
    Integration.objects.create(
        name="Demo",
        api_key="test123",
        target_url="https://webhook.site/b60266e3-fb4e-4f0c-9e13-487229fc86c0"
    )
    print("Seed created!")
