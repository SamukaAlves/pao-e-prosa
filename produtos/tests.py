from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Produto


class CatalogoTests(TestCase):
    def setUp(self):
        self.paes = Categoria.objects.create(nome='Pães')
        self.bolos = Categoria.objects.create(nome='Bolos')
        self.produto = Produto.objects.create(
            categoria=self.paes,
            nome='Pão francês',
            descricao='Pão fresquinho',
            preco='0.90',
            disponivel=True,
        )

    def test_cardapio_lista_produtos_disponiveis(self):
        resposta = self.client.get(reverse('produtos:cardapio'))
        self.assertContains(resposta, 'Pão francês')

    def test_pesquisa_filtra_por_nome(self):
        resposta = self.client.get(reverse('produtos:cardapio'), {'q': 'francês'})
        self.assertContains(resposta, 'Pão francês')

        resposta = self.client.get(reverse('produtos:cardapio'), {'q': 'chocolate'})
        self.assertContains(resposta, 'Nenhum produto encontrado')

    def test_filtro_categoria_e_ordenacao(self):
        Produto.objects.create(
            categoria=self.paes,
            nome='Pão integral',
            preco='14.90',
            disponivel=True,
        )
        resposta = self.client.get(reverse('produtos:cardapio'), {
            'categoria': self.paes.pk,
            'ordenar': 'preco_menor',
        })
        self.assertContains(resposta, 'Pão integral')
