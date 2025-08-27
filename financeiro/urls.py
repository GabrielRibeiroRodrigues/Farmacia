from django.urls import path
from . import views

app_name = 'financeiro'

urlpatterns = [
    path('', views.dashboard_financeiro, name='dashboard'),
    path('contas-pagar/', views.lista_contas_pagar, name='lista_contas_pagar'),
    path('contas-pagar/nova/', views.nova_conta_pagar, name='nova_conta_pagar'),
    path('contas-receber/', views.lista_contas_receber, name='lista_contas_receber'),
    path('fluxo-caixa/', views.fluxo_caixa, name='fluxo_caixa'),
    path('relatorios/', views.relatorios, name='relatorios'),
    path('relatorios/vendas/', views.relatorio_vendas, name='relatorio_vendas'),
    path('metas/', views.lista_metas, name='lista_metas'),
    path('metas/nova/', views.nova_meta, name='nova_meta'),
]
