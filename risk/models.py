from django.db import models
from users.models import TimeStampedModel

# manager model
from manager.models import Department, Process


class Risk(TimeStampedModel, models.Model):
    """Modelo de Risco"""

    class Level(models.TextChoices):
        VERY_LOW = 'verylow', "Muito Baixo"
        LOW = 'low', "Baixo"
        MEDIUM = 'medium', "Médiano"
        HIGH = 'high', "Alto"
        VERY_HIGH = 'veryhigh', "Muito Alto"

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="risks"
    )

    process = models.ForeignKey(
        Process,
        on_delete=models.CASCADE,
        related_name="risks"
    )

    order = models.PositiveIntegerField()

    description = models.TextField(max_length=500)

    level = models.CharField(
        max_length=12,
        choices=Level.choices
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['process', 'order'],
                name='unique_risk_order_per_process'
            )
        ]

    def __str__(self) -> str:
        return str(self.order)
