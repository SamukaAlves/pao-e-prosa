from unittest.mock import patch

from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .forms import CadastroForm
from .models import PerfilCliente


class AuthenticationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='cliente',
            email='cliente@example.com',
            password='SenhaSegura123',
            first_name='Cliente',
        )
        PerfilCliente.objects.create(usuario=self.user)

    def test_login_por_usuario_e_logout(self):
        resposta = self.client.post(reverse('usuarios:login'), {
            'username': 'cliente',
            'password': 'SenhaSegura123',
        })
        self.assertRedirects(resposta, reverse('usuarios:minha_conta'))
        self.assertTrue('_auth_user_id' in self.client.session)

        resposta = self.client.get(reverse('usuarios:logout'))
        self.assertRedirects(resposta, reverse('core:home'))

    def test_login_por_email(self):
        resposta = self.client.post(reverse('usuarios:login'), {
            'username': 'cliente@example.com',
            'password': 'SenhaSegura123',
        })
        self.assertRedirects(resposta, reverse('usuarios:minha_conta'))

    def test_paginas_restritas(self):
        resposta = self.client.get(reverse('usuarios:minha_conta'))
        self.assertEqual(resposta.status_code, 302)
        self.assertIn('entrar', resposta.url)


class RegistrationTests(TestCase):
    def cadastro_data(self, **overrides):
        data = {
            'first_name': 'Ana',
            'last_name': 'Silva',
            'email': 'ana@example.com',
            'username': 'ana_silva',
            'password1': 'UmaSenha!Forte456',
            'password2': 'UmaSenha!Forte456',
        }
        data.update(overrides)
        return data

    def test_formulario_exibe_orientacao_para_senha_forte(self):
        response = self.client.get(reverse('usuarios:cadastro'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Dica de segurança: use uma senha longa e difícil de adivinhar.',
        )

    def test_cadastro_valido_cria_usuario_com_senha_protegida(self):
        response = self.client.post(
            reverse('usuarios:cadastro'),
            self.cadastro_data(),
        )

        self.assertRedirects(response, reverse('usuarios:minha_conta'))
        user = User.objects.get(username='ana_silva')
        self.assertTrue(user.check_password('UmaSenha!Forte456'))
        self.assertTrue(PerfilCliente.objects.filter(usuario=user).exists())
        self.assertEqual(self.client.session['_auth_user_id'], str(user.pk))

    def test_username_duplicado_exibe_erro_e_preserva_dados(self):
        User.objects.create_user(username='ana_silva', password='SenhaValida!456')

        response = self.client.post(
            reverse('usuarios:cadastro'),
            self.cadastro_data(),
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Este nome de usuário já está em uso. Escolha outro.')
        self.assertEqual(response.context['form']['first_name'].value(), 'Ana')
        self.assertEqual(User.objects.filter(username='ana_silva').count(), 1)

    def test_email_duplicado_exibe_erro(self):
        User.objects.create_user(
            username='outra_pessoa',
            email='ANA@example.com',
            password='SenhaValida!456',
        )

        response = self.client.post(
            reverse('usuarios:cadastro'),
            self.cadastro_data(),
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Este e-mail já está cadastrado. Utilize outro endereço ou acesse sua conta.',
        )
        self.assertEqual(User.objects.count(), 1)

    def test_senhas_diferentes_sao_mostradas_junto_a_confirmacao(self):
        response = self.client.post(
            reverse('usuarios:cadastro'),
            self.cadastro_data(password2='OutraSenha!654'),
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Os dois campos de senha não correspondem.')
        self.assertEqual(response.context['form']['password2'].value(), 'OutraSenha!654')
        self.assertFalse(User.objects.filter(username='ana_silva').exists())

    def test_campos_obrigatorios_vazios_impedem_cadastro(self):
        response = self.client.post(
            reverse('usuarios:cadastro'),
            self.cadastro_data(
                first_name='',
                last_name='',
                email='',
                username='',
                password1='',
                password2='',
            ),
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertEqual(User.objects.count(), 0)

    def test_colisao_de_username_durante_gravacao_volta_ao_formulario(self):
        original_is_valid = CadastroForm.is_valid

        def validate_then_insert_duplicate(form):
            valid = original_is_valid(form)
            if valid:
                User.objects.create_user(
                    username=form.cleaned_data['username'],
                    password='SenhaValida!456',
                )
            return valid

        with patch('usuarios.views.CadastroForm.is_valid', validate_then_insert_duplicate):
            response = self.client.post(
                reverse('usuarios:cadastro'),
                self.cadastro_data(),
            )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Este nome de usuário já está em uso. Escolha outro.')
        self.assertTrue(
            any(
                str(message) == 'Este nome de usuário já está em uso. Escolha outro.'
                for message in response.context['messages']
            )
        )
        self.assertEqual(User.objects.filter(username='ana_silva').count(), 1)
        self.assertEqual(PerfilCliente.objects.count(), 0)

    def test_reenvio_de_cadastro_valido_bloqueia_username_duplicado(self):
        data = self.cadastro_data()
        first_response = self.client.post(reverse('usuarios:cadastro'), data)
        self.assertRedirects(first_response, reverse('usuarios:minha_conta'))

        self.client.logout()
        second_response = self.client.post(reverse('usuarios:cadastro'), data)

        self.assertEqual(second_response.status_code, 200)
        self.assertContains(second_response, 'Este nome de usuário já está em uso. Escolha outro.')
        self.assertEqual(User.objects.filter(username='ana_silva').count(), 1)
