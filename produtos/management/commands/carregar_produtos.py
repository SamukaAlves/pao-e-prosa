from decimal import Decimal

from django.core.management.base import BaseCommand

from produtos.models import Categoria, Produto


class Command(BaseCommand):
    help = 'Carrega de forma idempotente categorias e produtos ilustrativos.'

    def handle(self, *args, **options):
        categorias = {
            'Pães': ('Pães artesanais assados diariamente.', ''),
            'Bolos': ('Bolos para acompanhar o café ou celebrar momentos.', ''),
            'Salgados': ('Salgados fresquinhos para qualquer hora.', ''),
            'Doces': ('Doces clássicos e porções especiais.', ''),
            'Bebidas': ('Bebidas geladas para acompanhar seu pedido.', ''),
            'Cafés': ('Cafés preparados para aproveitar o melhor da padaria.', ''),
        }
        for nome, (descricao, imagem) in categorias.items():
            Categoria.objects.update_or_create(
                nome=nome,
                defaults={'descricao': descricao, 'imagem': imagem, 'ativo': True},
            )

        produtos = [
            ('Pães', 'Pão francês', 'Crosta dourada e miolo macio, assado em pequenas fornadas.', '0.90', 'img/produtos/pao-frances.jpg', True),
            ('Pães', 'Pão de forma', 'Fatia macia e versátil para cafés da manhã e lanches.', '12.90', 'img/produtos/pao-de-forma.jpg', False),
            ('Pães', 'Pão de queijo', 'Tradicional pão de queijo com sabor marcante.', '3.50', 'img/produtos/pao-de-queijo.jpg', True),
            ('Pães', 'Pão integral', 'Pão integral com textura equilibrada e sabor tostado.', '14.90', 'img/produtos/pao-integral.jpg', False),
            ('Pães', 'Croissant', 'Massa folhada amanteigada e dourada.', '8.90', 'img/produtos/croissant.jpg', True),
            ('Bolos', 'Bolo de cenoura', 'Bolo fofinho de cenoura com cobertura de chocolate.', '12.90', 'img/produtos/bolo-de-cenoura.jpg', True),
            ('Bolos', 'Bolo de chocolate', 'Fatia generosa de bolo de chocolate.', '13.90', 'img/produtos/bolo-de-chocolate.jpg', True),
            ('Bolos', 'Bolo de milho', 'Bolo macio com sabor caseiro de milho.', '11.90', 'img/produtos/bolo-de-milho.jpg', False),
            ('Salgados', 'Coxinha', 'Salgado crocante recheado com frango.', '7.50', 'img/produtos/coxinha.jpg', True),
            ('Salgados', 'Empada', 'Empada com massa leve e recheio saboroso.', '7.90', 'img/produtos/empada.jpg', False),
            ('Salgados', 'Enroladinho de queijo', 'Massa dourada recheada com queijo.', '8.50', 'img/produtos/enroladinho-de-queijo.jpg', True),
            ('Doces', 'Brigadeiro', 'Doce clássico de chocolate com acabamento tradicional.', '4.50', 'img/produtos/brigadeiro.jpg', True),
            ('Doces', 'Donut', 'Donut macio com cobertura doce.', '9.90', 'img/produtos/donut.jpg', False),
            ('Doces', 'Sonho', 'Sonho recheado e levemente polvilhado.', '7.90', 'img/produtos/sonho.jpg', True),
            ('Bebidas', 'Suco de laranja', 'Suco refrescante de laranja.', '8.90', 'img/produtos/suco-de-laranja.jpg', False),
            ('Bebidas', 'Refrigerante', 'Refrigerante gelado em lata.', '6.50', 'img/produtos/refrigerante.jpg', False),
            ('Cafés', 'Café', 'Café fresco preparado na hora.', '6.00', 'img/produtos/cafe.jpg', True),
        ]

        criados = 0
        atualizados = 0
        for categoria_nome, nome, descricao, preco, imagem, destaque in produtos:
            categoria = Categoria.objects.get(nome=categoria_nome)
            _, created = Produto.objects.update_or_create(
                nome=nome,
                defaults={
                    'categoria': categoria,
                    'descricao': descricao,
                    'preco': Decimal(preco),
                    'imagem': imagem,
                    'disponivel': True,
                    'destaque': destaque,
                },
            )
            criados += 1 if created else 0
            atualizados += 0 if created else 1

        self.stdout.write(self.style.SUCCESS(
            f'Carga concluída: {criados} produtos criados e {atualizados} atualizados.'
        ))
