from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Sum, Count
from django.utils import timezone
from usuarios.models import Usuario
from vendas.models import Venda, ItemVenda
from produtos.models import Produto, MovimentacaoEstoque
from financeiro.models import FluxoCaixa


def home(request):
    """Página inicial do sistema"""
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    
    context = {
        'titulo': 'Farmácia SaaS - Sistema de Gestão Completo'
    }
    return render(request, 'core/home.html', context)


@login_required
def dashboard(request):
    """Dashboard principal do sistema"""
    # Estatísticas básicas
    total_produtos = Produto.objects.filter(ativo=True).count()
    total_clientes = Usuario.objects.filter(tipo_usuario='cliente', is_active=True).count()
    vendas_hoje = Venda.objects.filter(data_venda__date=timezone.now().date()).count()
    
    # Vendas do mês atual
    hoje = timezone.now()
    inicio_mes = hoje.replace(day=1)
    vendas_mes = Venda.objects.filter(
        data_venda__gte=inicio_mes,
        status__in=['pago', 'entregue']
    ).aggregate(
        total=Sum('total'),
        quantidade=Count('id')
    )
    
    # Produtos com estoque baixo
    produtos_estoque_baixo = []
    for produto in Produto.objects.filter(ativo=True):
        if produto.estoque_baixo:
            produtos_estoque_baixo.append(produto)
    
    # Últimas vendas
    ultimas_vendas = Venda.objects.select_related('cliente', 'funcionario').order_by('-data_venda')[:10]
    
    # Fluxo de caixa recente
    fluxo_caixa_recente = FluxoCaixa.objects.select_related('usuario').order_by('-data_operacao')[:10]
    
    context = {
        'total_produtos': total_produtos,
        'total_clientes': total_clientes,
        'vendas_hoje': vendas_hoje,
        'vendas_mes_total': vendas_mes['total'] or 0,
        'vendas_mes_quantidade': vendas_mes['quantidade'] or 0,
        'produtos_estoque_baixo': produtos_estoque_baixo[:5],
        'ultimas_vendas': ultimas_vendas,
        'fluxo_caixa_recente': fluxo_caixa_recente,
    }
    
    return render(request, 'core/dashboard.html', context)


def login_view(request):
    """View para login de usuários"""
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bem-vindo, {user.first_name or user.username}!')
                next_url = request.GET.get('next', 'core:dashboard')
                return redirect(next_url)
            else:
                messages.error(request, 'Usuário ou senha inválidos.')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'core/login.html', {'form': form})


@login_required
def logout_view(request):
    """View para logout de usuários"""
    logout(request)
    messages.success(request, 'Você foi desconectado com sucesso.')
    return redirect('core:home')


def register_view(request):
    """View para registro de novos usuários (clientes)"""
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        # Implementar formulário de registro
        pass
    
    return render(request, 'core/register.html')
