from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages


@login_required
def perfil(request):
    """Visualizar perfil do usuário"""
    return render(request, 'usuarios/perfil.html')


@login_required
def editar_perfil(request):
    """Editar perfil do usuário"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'usuarios/editar_perfil.html')


@login_required
def lista_funcionarios(request):
    """Listar funcionários (apenas admin)"""
    if not request.user.is_admin:
        messages.error(request, 'Acesso negado.')
        return render(request, 'core/dashboard.html')
    
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'usuarios/lista_funcionarios.html')


@login_required
def novo_funcionario(request):
    """Adicionar novo funcionário"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'usuarios/novo_funcionario.html')


@login_required
def editar_funcionario(request, pk):
    """Editar funcionário"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'usuarios/editar_funcionario.html')


@login_required
def lista_clientes(request):
    """Listar clientes"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'usuarios/lista_clientes.html')


@login_required
def detalhes_cliente(request, pk):
    """Visualizar detalhes do cliente"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'usuarios/detalhes_cliente.html')
