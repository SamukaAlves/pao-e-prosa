from django.contrib import messages
from django.contrib.auth import get_user_model, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import redirect, render

from .forms import (
    USERNAME_ALREADY_EXISTS_MESSAGE,
    CadastroForm,
    LoginForm,
)
from .models import PerfilCliente


def login(request):
    if request.user.is_authenticated:
        return redirect('usuarios:minha_conta')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            messages.success(request, f'Bem-vindo, {request.user.first_name or request.user.username}!')
            return redirect(request.GET.get('next') or 'usuarios:minha_conta')
    else:
        form = LoginForm(request)
    return render(request, 'usuarios/login.html', {'form': form})


def cadastro(request):
    if request.user.is_authenticated:
        return redirect('usuarios:minha_conta')
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save(commit=False)
                    user.first_name = form.cleaned_data['first_name']
                    user.last_name = form.cleaned_data['last_name']
                    user.email = form.cleaned_data['email']
                    user.save()
                    PerfilCliente.objects.create(
                        usuario=user,
                        telefone=form.cleaned_data.get('telefone', ''),
                    )
            except IntegrityError:
                User = get_user_model()
                if User.objects.filter(username=form.cleaned_data['username']).exists():
                    form.add_error('username', USERNAME_ALREADY_EXISTS_MESSAGE)
                    messages.error(request, USERNAME_ALREADY_EXISTS_MESSAGE)
                else:
                    raise
            else:
                auth_login(request, user)
                messages.success(request, 'Sua conta foi criada com sucesso.')
                return redirect('usuarios:minha_conta')
    else:
        form = CadastroForm()
    return render(request, 'usuarios/cadastro.html', {'form': form})


@login_required
def minha_conta(request):
    perfil, _ = PerfilCliente.objects.get_or_create(usuario=request.user)
    return render(request, 'usuarios/minha_conta.html', {'perfil': perfil})


@login_required
def logout(request):
    auth_logout(request)
    messages.success(request, 'Você saiu da sua conta.')
    return redirect('core:home')
