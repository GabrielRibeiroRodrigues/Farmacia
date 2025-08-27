from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages


@login_required
def lista_entregas(request):
    """Listar entregas"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'delivery/lista_entregas.html')


@login_required
def lista_areas_entrega(request):
    """Listar áreas de entrega"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'delivery/lista_areas_entrega.html')


@login_required
def nova_area_entrega(request):
    """Nova área de entrega"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'delivery/nova_area_entrega.html')


@login_required
def pedidos_online(request):
    """Pedidos online"""
    return render(request, 'delivery/pedidos_online.html')


@login_required
def carrinho(request):
    """Carrinho de compras"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'delivery/carrinho.html')


@login_required
def adicionar_carrinho(request, produto_id):
    """Adicionar produto ao carrinho"""
    messages.info(request, 'Produto adicionado ao carrinho! (funcionalidade em desenvolvimento)')
    return render(request, 'delivery/carrinho.html')


@login_required
def finalizar_pedido(request):
    """Finalizar pedido"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'delivery/finalizar_pedido.html')


@login_required
def lista_promocoes(request):
    """Listar promoções"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'delivery/lista_promocoes.html')


@login_required
def nova_promocao(request):
    """Nova promoção"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'delivery/nova_promocao.html')
