from django.urls import path

from . import views

app_name = 'produtos'

urlpatterns = [
    path('', views.cardapio, name='cardapio'),
    path('<int:produto_id>/', views.detalhe, name='detalhe'),
]
