from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .models import Categoria, Produto


def cardapio(request):
    categorias = Categoria.objects.filter(ativo=True).order_by('nome')
    produtos = Produto.objects.filter(disponivel=True, categoria__ativo=True).select_related('categoria')

    categoria_id = request.GET.get('categoria', '').strip()
    if categoria_id:
        produtos = produtos.filter(categoria_id=categoria_id)

    busca = request.GET.get('q', '').strip()
    if busca:
        produtos = produtos.filter(
            Q(nome__icontains=busca) | Q(descricao__icontains=busca)
        )

    ordenacao = request.GET.get('ordenar', '')
    if ordenacao == 'preco_menor':
        produtos = produtos.order_by('preco')
    elif ordenacao == 'preco_maior':
        produtos = produtos.order_by('-preco')
    elif ordenacao == 'nome':
        produtos = produtos.order_by('nome')
    else:
        produtos = produtos.order_by('-destaque', 'nome')

    return render(request, 'produtos/cardapio.html', {
        'categorias': categorias,
        'produtos': produtos,
        'categoria_id': categoria_id,
        'busca': busca,
        'ordenacao': ordenacao,
    })


def detalhe(request, produto_id):
    produto = get_object_or_404(
        Produto.objects.select_related('categoria'),
        pk=produto_id,
        disponivel=True,
        categoria__ativo=True,
    )
    relacionados = Produto.objects.filter(
        categoria=produto.categoria,
        disponivel=True,
    ).exclude(pk=produto.pk)[:4]
    return render(request, 'produtos/detalhe.html', {
        'produto': produto,
        'relacionados': relacionados,
    })
