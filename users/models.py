from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('COORDINADOR', 'Coordinador'),
        ('COLABORADOR', 'Colaborador'),
        ('SOLICITANTE', 'Solicitante'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='SOLICITANTE')

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
