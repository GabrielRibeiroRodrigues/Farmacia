from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages


@login_required
def lista_vendas(request):
    """Listar vendas"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'vendas/lista_vendas.html')


@login_required
def nova_venda(request):
    """Nova venda"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'vendas/nova_venda.html')


@login_required
def detalhes_venda(request, pk):
    """Detalhes da venda"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'vendas/detalhes_venda.html')


@login_required
def editar_venda(request, pk):
    """Editar venda"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'vendas/editar_venda.html')


@login_required
def ponto_venda(request):
    """Ponto de venda (PDV)"""
    return render(request, 'vendas/ponto_venda.html')


@login_required
def lista_notas_fiscais(request):
    """Listar notas fiscais"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'vendas/lista_notas_fiscais.html')


@login_required
def lista_receitas(request):
    """Listar receitas"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'vendas/lista_receitas.html')


@login_required
def nova_receita(request):
    """Nova receita"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'vendas/nova_receita.html')
