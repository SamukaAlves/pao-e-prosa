from django.contrib import admin
from .models import PerfilCliente


@admin.register(PerfilCliente)
class PerfilClienteAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'telefone', 'cidade')
    search_fields = ('usuario__username', 'usuario__email', 'telefone')
