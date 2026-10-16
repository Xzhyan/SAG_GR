from django.db import models

# manager model
from manager.models import Process, ProcessStep


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SourceRisk(TimeStampedModel, models.Model):
    """Modelo das fontes de risco"""

    name = models.CharField(
        max_length=100,
        null=False,
        blank=False
    )

    description = models.TextField(
        max_length=200,
        null=False,
        blank=False
    )

    def __str__(self):
        return self.name


class Risk(TimeStampedModel, models.Model):
    """Modelo de Risco"""

    class Effectiveness(models.TextChoices):
        EFICAZ = "EFICAZ", "Eficaz"
        INEFICAZ = "INEFICAZ", "Ineficaz"
        NAO_AVALIADO = "NAO_AVALIADO", "Não avaliado"
        NAO_CASO = "NAO_CASO", "Não é o caso"


    order = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    process = models.ForeignKey(
        Process,
        on_delete=models.CASCADE,
        related_name="risks"
    )

    # Em que etapa do processo o risco ocorre
    objective = models.ForeignKey(
        ProcessStep,
        on_delete=models.PROTECT,
        related_name="risks"
    )

    # Definição do risco propriamente dito
    inherent_risk = models.TextField(max_length=500)

    # ----- AVALIAÇÃO DE RISCOS ----- #

    # Qual a fonte causadora do risco
    source_risk = models.ForeignKey(
        SourceRisk,
        on_delete=models.PROTECT,
        related_name="risks"
    )

    # Definição do que pode causar esse risco
    vulnerability = models.TextField(max_length=500)

    # Definição da consequência se o risco acontecer
    consequence = models.TextField(max_length=500)

    probability_risk = models.PositiveIntegerField(
        null=False,
        blank=False
    )
    
    intensity_risk = models.PositiveIntegerField(
        null=False,
        blank=False
    )

    # ----- ATIVIDADE DE CONTROLE ----- #

    # Definição sobre o que pode ser feito para prevenir que o risco ocorra
    preventive_control = models.TextField(max_length=500)

    # Definicação do que pode ser feito para detectar o risco
    detection_control = models.TextField(max_length=500)

    contingency_plan = models.TextField(max_length=500)

    probability_control = models.PositiveIntegerField(
        null=False,
        blank=False
    )
    
    intensity_control = models.PositiveIntegerField(
        null=False,
        blank=False
    )

    # ----- MONITORAMENTO ----- #
    
    # Eficacia dos controles preventivos
    effectiveness_control = models.CharField(
        max_length=15,
        choices=Effectiveness.choices,
        null=False,
        blank=False
    )

    # Eficacia dos controles de detecção, plano de contingência
    effectiveness_detection = models.CharField(
        max_length=15,
        choices=Effectiveness.choices,
        null=False,
        blank=False
    )

    probability_monitoring = models.PositiveIntegerField(
        null=False,
        blank=False
    )
    
    intensity_monitoring = models.PositiveIntegerField(
        null=False,
        blank=False
    )

    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['process', 'order'],
                name='unique_risk_order_per_process'
            )
        ]

    def __str__(self) -> str:
        return self.inherent_risk
