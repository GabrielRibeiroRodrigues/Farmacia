from django.contrib import admin
from .models import Usuario, PerfilFuncionario, PerfilCliente


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'tipo_usuario', 'is_active', 'date_joined']
    list_filter = ['tipo_usuario', 'is_active', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name', 'cpf']
    ordering = ['-date_joined']


@admin.register(PerfilFuncionario)
class PerfilFuncionarioAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'cargo', 'data_admissao']
    list_filter = ['cargo', 'data_admissao']
    search_fields = ['usuario__username', 'cargo']


@admin.register(PerfilCliente)
class PerfilClienteAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'data_ultima_compra', 'total_compras']
    list_filter = ['data_ultima_compra']
    search_fields = ['usuario__username']
