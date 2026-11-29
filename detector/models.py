
import uuid
from django.db import models
from django.contrib.auth.models import User


class PredictionHistory(models.Model):

    PREDICTION_CHOICES = [
        ('REAL', 'REAL'),
        ('FAKE', 'FAKE'),
        ('UNVERIFIED', 'UNVERIFIED'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='predictions'
    )

    prediction_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    news_text = models.TextField()

    prediction = models.CharField(
        max_length=15,
        choices=PREDICTION_CHOICES
    )

    confidence = models.FloatField(default=0)

    real_probability = models.FloatField(default=0)

    fake_probability = models.FloatField(default=0)

    influential_words = models.JSONField(default=list)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prediction} - {self.created_at}"
