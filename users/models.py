from __future__ import annotations

# django
from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin

# Department model
from manager.models import Department

class CustomUserManager(BaseUserManager):
    def create_user(self, username: str, role: str, password: str | None = None) -> CustomUser:
        if not username:
            raise ValueError("O nome de usuário é obrigatório")

        user = self.model(
            username=username,
            role=role
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username: str, password: str | None = None) -> CustomUser:
        user = self.create_user(
            username,
            role='admin',
            password=password
        )
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class CustomUser(TimeStampedModel, AbstractBaseUser, PermissionsMixin):
    ROLES = (
        ('admin', "Administrador"),
        ('manager', "Gestor"),
        ('risk_manager', "Gestor de Riscos"),
        ('staff', "Chefe do Setor"),
        ('auditor', "Auditor"),
    )

    username = models.CharField(
        max_length=150,
        unique=True
    )

    role = models.CharField(
        max_length=12,
        choices=ROLES,
        default='auditor'
    )

    is_staff = models.BooleanField(default=False)

    is_superuser = models.BooleanField(default=False)
    
    is_active = models.BooleanField(default=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    def __str__(self) -> str:
        return self.username


class AccessRequest(TimeStampedModel, models.Model):
    """Modelo de requisição de acesso ao sistema"""

    # class Function(models.TextChoices):
    #     MANAGER = "manager", "Gestor"
    #     RISK_MANAGER = "risk_manager", "Gestor de Riscos"

    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="accessrequests"
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="accessrequests"
    )

    # function = models.CharField(
    #     max_length=200,
    #     null=False
    # )
    
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username
