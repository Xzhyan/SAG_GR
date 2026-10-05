from django.conf import settings
from django.db import models

# Modelo do usuário
User = settings.AUTH_USER_MODEL

# models
from manager.models import Department


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Document(TimeStampedModel, models.Model):
    """Modelo dos documentos"""

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="documents",
        null=False,
        blank=False
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        null=False,
        blank=False
    )

    name = models.TextField(
        max_length=150,
        null=False,
        blank=False
    )

    file = models.FileField()

    def __str__(self):
        return self.name
