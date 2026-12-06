from django.test import TestCase
from django.urls import reverse

from produtos.models import Categoria, Produto


class CartTests(TestCase):
    def setUp(self):
        categoria = Categoria.objects.create(nome='Pães')
        self.produto = Produto.objects.create(
            categoria=categoria,
            nome='Pão francês',
            preco='0.90',
            disponivel=True,
        )

    def test_adicionar_alterar_e_remover_item(self):
        resposta = self.client.post(
            reverse('pedidos:adicionar_carrinho', args=[self.produto.pk]),
            {'quantidade': '2'},
        )
        self.assertRedirects(resposta, reverse('pedidos:carrinho'))
        carrinho = self.client.session['cart']
        self.assertEqual(carrinho[str(self.produto.pk)], 2)

        resposta = self.client.post(
            reverse('pedidos:alterar_carrinho', args=[self.produto.pk]),
            {'quantidade': '3'},
        )
        self.assertRedirects(resposta, reverse('pedidos:carrinho'))
        self.assertEqual(self.client.session['cart'][str(self.produto.pk)], 3)

        resposta = self.client.post(
            reverse('pedidos:remover_carrinho', args=[self.produto.pk]),
        )
        self.assertRedirects(resposta, reverse('pedidos:carrinho'))
        self.assertNotIn(str(self.produto.pk), self.client.session['cart'])

    def test_quantidade_invalida_e_produto_indisponivel(self):
        resposta = self.client.post(
            reverse('pedidos:adicionar_carrinho', args=[self.produto.pk]),
            {'quantidade': '0'},
        )
        self.assertEqual(resposta.status_code, 302)
        self.assertNotIn('cart', self.client.session)

        self.produto.disponivel = False
        self.produto.save()
        resposta = self.client.get(reverse('produtos:detalhe', args=[self.produto.pk]))
        self.assertEqual(resposta.status_code, 404)
