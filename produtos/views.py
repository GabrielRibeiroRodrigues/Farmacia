from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Produto, Categoria, Fornecedor


@login_required
def lista_produtos(request):
    """Listar todos os produtos"""
    produtos = Produto.objects.filter(ativo=True).select_related('categoria', 'fornecedor')
    context = {'produtos': produtos}
    return render(request, 'produtos/lista_produtos.html', context)


@login_required
def novo_produto(request):
    """Adicionar novo produto"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'produtos/novo_produto.html')


@login_required
def detalhes_produto(request, pk):
    """Visualizar detalhes do produto"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'produtos/detalhes_produto.html')


@login_required
def editar_produto(request, pk):
    """Editar produto"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'produtos/editar_produto.html')


@login_required
def lista_categorias(request):
    """Listar categorias"""
    categorias = Categoria.objects.filter(ativo=True)
    context = {'categorias': categorias}
    return render(request, 'produtos/lista_categorias.html', context)


@login_required
def nova_categoria(request):
    """Adicionar nova categoria"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'produtos/nova_categoria.html')


@login_required
def lista_fornecedores(request):
    """Listar fornecedores"""
    fornecedores = Fornecedor.objects.filter(ativo=True)
    context = {'fornecedores': fornecedores}
    return render(request, 'produtos/lista_fornecedores.html', context)


@login_required
def novo_fornecedor(request):
    """Adicionar novo fornecedor"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'produtos/novo_fornecedor.html')


@login_required
def controle_estoque(request):
    """Controle de estoque"""
    produtos = Produto.objects.filter(ativo=True).select_related('categoria', 'fornecedor')
    produtos_estoque_baixo = [p for p in produtos if p.estoque_baixo]
    context = {
        'produtos': produtos,
        'produtos_estoque_baixo': produtos_estoque_baixo
    }
    return render(request, 'produtos/controle_estoque.html', context)


@login_required
def lista_lotes(request):
    """Listar lotes"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'produtos/lista_lotes.html')


@login_required
def movimentacoes_estoque(request):
    """Movimentações de estoque"""
    messages.info(request, 'Funcionalidade em desenvolvimento.')
    return render(request, 'produtos/movimentacoes_estoque.html')
