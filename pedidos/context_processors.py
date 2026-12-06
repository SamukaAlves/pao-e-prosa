from .views import get_cart


def carrinho(request):
    cart = get_cart(request)
    return {
        'cart_item_count': cart['item_count'],
        'cart_total': cart['total'],
    }
