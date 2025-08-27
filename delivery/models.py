from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class AreaEntrega(models.Model):
    nome = models.CharField(max_length=100)
    cep_inicio = models.CharField(max_length=9)
    cep_fim = models.CharField(max_length=9)
    taxa_entrega = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(Decimal('0'))])
    tempo_entrega_min = models.PositiveIntegerField(help_text="Tempo mínimo em minutos")
    tempo_entrega_max = models.PositiveIntegerField(help_text="Tempo máximo em minutos")
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'area_entrega'
        verbose_name = 'Área de Entrega'
        verbose_name_plural = 'Áreas de Entrega'
        ordering = ['nome']
    
    def __str__(self):
        return f"{self.nome} - R$ {self.taxa_entrega}"


class Entrega(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('preparando', 'Preparando'),
        ('saiu_entrega', 'Saiu para Entrega'),
        ('entregue', 'Entregue'),
        ('cancelado', 'Cancelado'),
    ]
    
    venda = models.OneToOneField('vendas.Venda', on_delete=models.CASCADE, related_name='entrega')
    area_entrega = models.ForeignKey(AreaEntrega, on_delete=models.PROTECT)
    endereco_entrega = models.TextField()
    cep_entrega = models.CharField(max_length=9)
    cidade_entrega = models.CharField(max_length=100)
    estado_entrega = models.CharField(max_length=2)
    complemento = models.CharField(max_length=200, blank=True, null=True)
    referencia = models.TextField(blank=True, null=True)
    telefone_contato = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    tempo_estimado = models.PositiveIntegerField(help_text="Tempo em minutos")
    taxa_entrega = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(Decimal('0'))])
    entregador = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT, blank=True, null=True, related_name='entregas')
    data_saida = models.DateTimeField(blank=True, null=True)
    data_entrega = models.DateTimeField(blank=True, null=True)
    observacoes = models.TextField(blank=True, null=True)
    avaliacao = models.PositiveIntegerField(blank=True, null=True, help_text="Avaliação de 1 a 5")
    comentario_avaliacao = models.TextField(blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'entrega'
        verbose_name = 'Entrega'
        verbose_name_plural = 'Entregas'
        ordering = ['-data_criacao']
    
    def __str__(self):
        return f"Entrega {self.venda.numero_venda} - {self.get_status_display()}"


class CarrinhoCompra(models.Model):
    cliente = models.ForeignKey('usuarios.Usuario', on_delete=models.CASCADE, related_name='carrinho')
    produto = models.ForeignKey('produtos.Produto', on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    data_adicao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'carrinho_compra'
        verbose_name = 'Item do Carrinho'
        verbose_name_plural = 'Itens do Carrinho'
        unique_together = [['cliente', 'produto']]
    
    def __str__(self):
        return f"{self.cliente.username} - {self.produto.nome} ({self.quantidade})"
    
    @property
    def subtotal(self):
        return self.quantidade * self.produto.preco_venda


class Favorito(models.Model):
    cliente = models.ForeignKey('usuarios.Usuario', on_delete=models.CASCADE, related_name='favoritos')
    produto = models.ForeignKey('produtos.Produto', on_delete=models.CASCADE)
    data_adicao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'favorito'
        verbose_name = 'Favorito'
        verbose_name_plural = 'Favoritos'
        unique_together = [['cliente', 'produto']]
        ordering = ['-data_adicao']
    
    def __str__(self):
        return f"{self.cliente.username} - {self.produto.nome}"


class Promocao(models.Model):
    TIPO_DESCONTO_CHOICES = [
        ('percentual', 'Percentual'),
        ('valor_fixo', 'Valor Fixo'),
        ('leve_pague', 'Leve X Pague Y'),
    ]
    
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    tipo_desconto = models.CharField(max_length=20, choices=TIPO_DESCONTO_CHOICES)
    valor_desconto = models.DecimalField(max_digits=10, decimal_places=2)
    valor_minimo_compra = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    produtos = models.ManyToManyField('produtos.Produto', blank=True)
    categorias = models.ManyToManyField('produtos.Categoria', blank=True)
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    limite_uso_cliente = models.PositiveIntegerField(default=1)
    limite_uso_total = models.PositiveIntegerField(blank=True, null=True)
    uso_atual = models.PositiveIntegerField(default=0)
    codigo_promocional = models.CharField(max_length=50, blank=True, null=True, unique=True)
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'promocao'
        verbose_name = 'Promoção'
        verbose_name_plural = 'Promoções'
        ordering = ['-data_criacao']
    
    def __str__(self):
        return self.nome
