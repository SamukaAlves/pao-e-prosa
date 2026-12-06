from django.test import TestCase
from django.urls import reverse

from core.models import MensagemContato


class CorePagesTests(TestCase):
    def test_sobre_e_contato_abrem(self):
        self.assertEqual(self.client.get(reverse('core:sobre')).status_code, 200)
        self.assertEqual(self.client.get(reverse('core:contato')).status_code, 200)

    def test_contato_valida_campos_e_registra_mensagem(self):
        url = reverse('core:contato')
        resposta = self.client.post(url, {
            'nome': 'Cliente Teste',
            'email': 'cliente@example.com',
            'telefone': '61999999999',
            'assunto': 'Informações',
            'mensagem': 'Gostaria de saber mais sobre os produtos.',
        })
        self.assertRedirects(resposta, url)
        self.assertTrue(MensagemContato.objects.filter(email='cliente@example.com').exists())

        resposta_invalida = self.client.post(url, {
            'nome': '',
            'email': 'invalido',
            'telefone': '',
            'assunto': '',
            'mensagem': 'curta',
        })
        self.assertEqual(resposta_invalida.status_code, 200)
