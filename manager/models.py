from django.db import models
from users.models import TimeStampedModel

class Organization(TimeStampedModel, models.Model):
    """Modelo da Organização ou Empresa"""

    STATE_CODES = ( # Códigos de estado
        ('AC', "Acre"),
        ('AL', "Alagoas"),
        ('AP', "Amapá"),
        ('AM', "Amazonas"),
        ('BA', "Bahia"),
        ('CE', "Ceará"),
        ('DF', "Distrito Federal"),
        ('ES', "Espírito Santo"),
        ('GO', "Goiás"),
        ('MA', "Maranhão"),
        ('MT', "Mato Grosso"),
        ('MS', "Mato Grosso do Sul"),
        ('MG', "Minas Gerais"),
        ('PA', "Pará"),
        ('PB', "Paraíba"),
        ('PR', "Paraná"),
        ('PE', "Pernambuco"),
        ('PI', "Piauí"),
        ('RJ', "Rio de Janeiro"),
        ('RN', "Rio Grande do Norte"),
        ('RS', "Rio Grande do Sul"),
        ('RO', "Rondônia"),
        ('RR', "Roraima"),
        ('SC', "Santa Catarina"),
        ('SP', "São Paulo"),
        ('SE', "Sergipe"),
        ('TO', "Tocantins"),
    )

    name = models.CharField(
        max_length=150,
        unique=True
    )

    acronym = models.CharField(
        max_length=20,
        blank=True
    )

    code = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    linked = models.CharField(
        max_length=255,
        blank=True
    )

    cnpj = models.CharField(
        max_length=18,
        unique=True,
        blank=True
    )
    
    email = models.EmailField(
        blank=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    address = models.CharField(
        max_length=255,
        blank=True
    )

    city = models.CharField(
        max_length=100,
        blank=True
    )

    state = models.CharField(
        max_length=2,
        choices=STATE_CODES
    )

    def __str__(self) -> str:
        return self.name
