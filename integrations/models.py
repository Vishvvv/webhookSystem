from django.db import models

class Integration(models.Model):
    name = models.CharField(max_length=100)
    api_key = models.CharField(max_length=255, unique=True)
    target_url = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
