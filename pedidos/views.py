from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from produtos.models import Produto


def get_cart(request):
    raw_cart = request.session.get('cart', {})
    cart_items = []
    total = Decimal('0')
    item_count = 0

    cleaned_cart = {}
    for product_id, quantity in raw_cart.items():
        try:
            quantity = int(quantity)
        except (TypeError, ValueError):
            continue
        if quantity < 1:
            continue
        produto = Produto.objects.filter(
            pk=int(product_id),
            disponivel=True,
            categoria__ativo=True,
        ).select_related('categoria').first()
        if not produto:
            continue
        subtotal = produto.preco * quantity
        cart_items.append({
            'produto': produto,
            'quantidade': quantity,
            'subtotal': subtotal,
        })
        cleaned_cart[str(produto.pk)] = quantity
        total += subtotal
        item_count += quantity

    if cleaned_cart != raw_cart:
        request.session['cart'] = cleaned_cart
    return {
        'items': cart_items,
        'total': total,
        'item_count': item_count,
    }


def carrinho(request):
    return render(request, 'pedidos/carrinho.html', {'cart': get_cart(request)})


@require_POST
def adicionar_carrinho(request, produto_id):
    produto = get_object_or_404(
        Produto,
        pk=produto_id,
        disponivel=True,
        categoria__ativo=True,
    )
    try:
        quantidade = int(request.POST.get('quantidade', 1))
    except (TypeError, ValueError):
        quantidade = 0
    if quantidade < 1 or quantidade > 99:
        messages.error(request, 'Informe uma quantidade válida entre 1 e 99.')
        return redirect(request.POST.get('next') or 'produtos:cardapio')

    cart = request.session.get('cart', {})
    cart[str(produto.pk)] = min(99, int(cart.get(str(produto.pk), 0)) + quantidade)
    request.session['cart'] = cart
    request.session.modified = True
    messages.success(request, f'{produto.nome} foi adicionado ao carrinho.')
    return redirect(request.POST.get('next') or 'pedidos:carrinho')


@require_POST
def alterar_carrinho(request, produto_id):
    try:
        quantidade = int(request.POST.get('quantidade', 1))
    except (TypeError, ValueError):
        quantidade = 0
    if quantidade < 1 or quantidade > 99:
        messages.error(request, 'A quantidade deve estar entre 1 e 99.')
        return redirect('pedidos:carrinho')

    cart = request.session.get('cart', {})
    if str(produto_id) in cart:
        cart[str(produto_id)] = quantidade
        request.session['cart'] = cart
        request.session.modified = True
    return redirect('pedidos:carrinho')


@require_POST
def remover_carrinho(request, produto_id):
    cart = request.session.get('cart', {})
    cart.pop(str(produto_id), None)
    request.session['cart'] = cart
    request.session.modified = True
    messages.success(request, 'Produto removido do carrinho.')
    return redirect('pedidos:carrinho')


@login_required
def checkout(request):
    return render(request, 'pedidos/checkout.html')


def confirmacao(request, pedido_id):
    return render(request, 'pedidos/confirmacao.html', {'pedido_id': pedido_id})


@login_required
def meus_pedidos(request):
    return render(request, 'pedidos/meus_pedidos.html')
