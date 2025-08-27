from django.urls import path
from . import views

app_name = 'delivery'

urlpatterns = [
    path('', views.lista_entregas, name='lista_entregas'),
    path('areas/', views.lista_areas_entrega, name='lista_areas_entrega'),
    path('areas/nova/', views.nova_area_entrega, name='nova_area_entrega'),
    path('pedidos/', views.pedidos_online, name='pedidos_online'),
    path('carrinho/', views.carrinho, name='carrinho'),
    path('carrinho/adicionar/<int:produto_id>/', views.adicionar_carrinho, name='adicionar_carrinho'),
    path('finalizar-pedido/', views.finalizar_pedido, name='finalizar_pedido'),
    path('promocoes/', views.lista_promocoes, name='lista_promocoes'),
    path('promocoes/nova/', views.nova_promocao, name='nova_promocao'),
]
