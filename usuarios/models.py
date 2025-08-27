from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    TIPO_USUARIO_CHOICES = [
        ('admin', 'Administrador'),
        ('funcionario', 'Funcionário'),
        ('cliente', 'Cliente'),
    ]
    
    tipo_usuario = models.CharField(
        max_length=20, 
        choices=TIPO_USUARIO_CHOICES, 
        default='cliente'
    )
    telefone = models.CharField(max_length=20, blank=True, null=True)
    cpf = models.CharField(max_length=14, blank=True, null=True, unique=True)
    data_nascimento = models.DateField(blank=True, null=True)
    endereco = models.TextField(blank=True, null=True)
    cep = models.CharField(max_length=9, blank=True, null=True)
    cidade = models.CharField(max_length=100, blank=True, null=True)
    estado = models.CharField(max_length=2, blank=True, null=True)
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'usuario'
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
    
    def __str__(self):
        return f"{self.username} - {self.get_tipo_usuario_display()}"
    
    @property
    def is_admin(self):
        return self.tipo_usuario == 'admin'
    
    @property
    def is_funcionario(self):
        return self.tipo_usuario == 'funcionario'
    
    @property
    def is_cliente(self):
        return self.tipo_usuario == 'cliente'


class PerfilFuncionario(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    cargo = models.CharField(max_length=100)
    salario = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    data_admissao = models.DateField()
    permissoes_especiais = models.TextField(blank=True, null=True, help_text="Permissões específicas do funcionário")
    
    class Meta:
        db_table = 'perfil_funcionario'
        verbose_name = 'Perfil do Funcionário'
        verbose_name_plural = 'Perfis dos Funcionários'
    
    def __str__(self):
        return f"{self.usuario.username} - {self.cargo}"


class PerfilCliente(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    data_ultima_compra = models.DateTimeField(blank=True, null=True)
    total_compras = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    credito_disponivel = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    preferencias_entrega = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'perfil_cliente'
        verbose_name = 'Perfil do Cliente'
        verbose_name_plural = 'Perfis dos Clientes'
    
    def __str__(self):
        return f"{self.usuario.username} - Cliente"
