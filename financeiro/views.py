from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages


@login_required
def dashboard_financeiro(request):
    """Dashboard financeiro"""
    return render(request, 'financeiro/dashboard.html')


@login_required
def lista_contas_pagar(request):
    """Listar contas a pagar"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/lista_contas_pagar.html')


@login_required
def nova_conta_pagar(request):
    """Nova conta a pagar"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/nova_conta_pagar.html')


@login_required
def lista_contas_receber(request):
    """Listar contas a receber"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/lista_contas_receber.html')


@login_required
def fluxo_caixa(request):
    """Fluxo de caixa"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/fluxo_caixa.html')


@login_required
def relatorios(request):
    """Relatórios financeiros"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/relatorios.html')


@login_required
def relatorio_vendas(request):
    """Relatório de vendas"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/relatorio_vendas.html')


@login_required
def lista_metas(request):
    """Listar metas"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/lista_metas.html')


@login_required
def nova_meta(request):
    """Nova meta"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'financeiro/nova_meta.html')
