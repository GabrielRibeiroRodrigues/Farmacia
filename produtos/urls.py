from django.urls import path
from . import views

app_name = 'produtos'

urlpatterns = [
    path('', views.lista_produtos, name='lista_produtos'),
    path('novo/', views.novo_produto, name='novo_produto'),
    path('<int:pk>/', views.detalhes_produto, name='detalhes_produto'),
    path('<int:pk>/editar/', views.editar_produto, name='editar_produto'),
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/nova/', views.nova_categoria, name='nova_categoria'),
    path('fornecedores/', views.lista_fornecedores, name='lista_fornecedores'),
    path('fornecedores/novo/', views.novo_fornecedor, name='novo_fornecedor'),
    path('estoque/', views.controle_estoque, name='controle_estoque'),
    path('estoque/lotes/', views.lista_lotes, name='lista_lotes'),
    path('estoque/movimentacoes/', views.movimentacoes_estoque, name='movimentacoes_estoque'),
]
