from django.urls import path

from . import views

app_name = 'usuarios'

urlpatterns = [
    path('entrar/', views.login, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('minha-conta/', views.minha_conta, name='minha_conta'),
    path('sair/', views.logout, name='logout'),
]
