from django.conf import settings
from django.db import models


class PerfilCliente(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil',
    )
    telefone = models.CharField(max_length=30, blank=True)
    endereco = models.CharField(max_length=255, blank=True)
    complemento = models.CharField(max_length=100, blank=True)
    cidade = models.CharField(max_length=100, blank=True)
    cep = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return f'Perfil de {self.usuario.get_full_name() or self.usuario.username}'
