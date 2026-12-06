from django.shortcuts import render
from django.contrib import messages
from django.shortcuts import redirect

from .forms import ContatoForm


def home(request):
    return render(request, 'core/home.html')


def sobre(request):
    return render(request, 'core/sobre.html')


def contato(request):
    if request.method == 'POST':
        form = ContatoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sua mensagem foi registrada com sucesso. Em breve entraremos em contato.')
            return redirect('core:contato')
    else:
        form = ContatoForm()
    contato_info = {
        'telefone': '(61) 3333-2026',
        'whatsapp': '5561999992026',
        'whatsapp_exibido': '(61) 99999-2026',
        'email': 'contato@paoeprosa.com.br',
        'endereco': 'Rua das Flores, 120 - Lago Sul, Brasília/DF',
        'horario': 'Segunda a sábado, das 6h às 20h',
    }
    return render(request, 'core/contato.html', {
        'form': form,
        'contato_info': contato_info,
    })
