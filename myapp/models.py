from django.db import models

# Create your models here.

class EmailPrediction(models.Model):
    content = models.TextField()
    prediction = models.CharField(max_length=20)  # e.g., 'flagged' or 'legitimate'
    created_at = models.DateTimeField(auto_now_add=True)
