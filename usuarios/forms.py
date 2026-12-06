from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import PerfilCliente


USERNAME_ALREADY_EXISTS_MESSAGE = 'Este nome de usuário já está em uso. Escolha outro.'
EMAIL_ALREADY_EXISTS_MESSAGE = 'Este e-mail já está cadastrado. Utilize outro endereço ou acesse sua conta.'


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Usuário ou e-mail',
        widget=forms.TextInput(attrs={'placeholder': 'Usuário ou e-mail', 'autofocus': True}),
    )
    password = forms.CharField(
        label='Senha',
        strip=False,
        widget=forms.PasswordInput(attrs={'placeholder': 'Sua senha'}),
    )

    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')
        if username and password:
            if '@' in username:
                user = User.objects.filter(email__iexact=username).first()
                if user:
                    username = user.username
            user = authenticate(
                request=self.request,
                username=username,
                password=password,
            )
            if user is None:
                raise forms.ValidationError(
                    'Usuário ou senha inválidos.',
                    code='invalid_login',
                )
            self.user_cache = user
            self.confirm_login_allowed(user)
        return self.cleaned_data


class CadastroForm(UserCreationForm):
    first_name = forms.CharField(label='Nome', max_length=150)
    last_name = forms.CharField(label='Sobrenome', max_length=150)
    email = forms.EmailField(label='E-mail')
    telefone = forms.CharField(label='Telefone', max_length=30, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('first_name', 'last_name', 'email', 'username')

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(USERNAME_ALREADY_EXISTS_MESSAGE)
        return username

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(EMAIL_ALREADY_EXISTS_MESSAGE)
        return email
