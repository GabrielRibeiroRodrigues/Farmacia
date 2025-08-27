from django.urls import path
from . import views

app_name = 'vendas'

urlpatterns = [
    path('', views.lista_vendas, name='lista_vendas'),
    path('nova/', views.nova_venda, name='nova_venda'),
    path('<int:pk>/', views.detalhes_venda, name='detalhes_venda'),
    path('<int:pk>/editar/', views.editar_venda, name='editar_venda'),
    path('pos/', views.ponto_venda, name='ponto_venda'),
    path('notas-fiscais/', views.lista_notas_fiscais, name='lista_notas_fiscais'),
    path('receitas/', views.lista_receitas, name='lista_receitas'),
    path('receitas/nova/', views.nova_receita, name='nova_receita'),
]
