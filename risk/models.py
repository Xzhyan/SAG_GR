from django.db import models
from users.models import TimeStampedModel


class Risk(TimeStampedModel, models.Model):
    """Modelo de Risco"""

    class Level(models.TextChoices):
        VERY_LOW = 'verylow', "Muito Baixo"
        LOW = 'low', "Baixo"
        MEDIUM = 'medium', "Médiano"
        HIGH = 'high', "Alto"
        VERY_HIGH = 'veryhigh', "Muito Alto"

    level = models.CharField(
        max_length=12,
        choices=Level.choices
    )
