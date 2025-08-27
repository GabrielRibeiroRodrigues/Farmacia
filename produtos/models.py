from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True, null=True)
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'categoria'
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Fornecedor(models.Model):
    nome = models.CharField(max_length=200)
    cnpj = models.CharField(max_length=18, unique=True)
    email = models.EmailField(blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    endereco = models.TextField(blank=True, null=True)
    cidade = models.CharField(max_length=100, blank=True, null=True)
    estado = models.CharField(max_length=2, blank=True, null=True)
    cep = models.CharField(max_length=9, blank=True, null=True)
    contato_responsavel = models.CharField(max_length=200, blank=True, null=True)
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'fornecedor'
        verbose_name = 'Fornecedor'
        verbose_name_plural = 'Fornecedores'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Produto(models.Model):
    TIPO_PRODUTO_CHOICES = [
        ('medicamento', 'Medicamento'),
        ('cosmético', 'Cosmético'),
        ('higiene', 'Higiene'),
        ('suplemento', 'Suplemento'),
        ('outros', 'Outros'),
    ]
    
    CLASSIFICACAO_CHOICES = [
        ('livre', 'Venda Livre'),
        ('controlado', 'Medicamento Controlado'),
        ('receita', 'Sob Receita'),
        ('generico', 'Genérico'),
        ('similar', 'Similar'),
    ]
    
    codigo_barras = models.CharField(max_length=50, unique=True)
    nome = models.CharField(max_length=200)
    nome_generico = models.CharField(max_length=200, blank=True, null=True)
    descricao = models.TextField(blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT)
    fornecedor = models.ForeignKey(Fornecedor, on_delete=models.PROTECT)
    tipo_produto = models.CharField(max_length=20, choices=TIPO_PRODUTO_CHOICES)
    classificacao = models.CharField(max_length=20, choices=CLASSIFICACAO_CHOICES)
    principio_ativo = models.CharField(max_length=200, blank=True, null=True)
    concentracao = models.CharField(max_length=100, blank=True, null=True)
    forma_farmaceutica = models.CharField(max_length=100, blank=True, null=True)
    preco_custo = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    preco_venda = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    margem_lucro = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    estoque_minimo = models.PositiveIntegerField(default=0)
    estoque_maximo = models.PositiveIntegerField(default=0)
    unidade_medida = models.CharField(max_length=20, default='UN')
    peso = models.DecimalField(max_digits=8, decimal_places=3, blank=True, null=True)
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    requer_receita = models.BooleanField(default=False)
    controlado = models.BooleanField(default=False)
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'produto'
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['nome']
    
    def __str__(self):
        return f"{self.nome} - {self.codigo_barras}"
    
    @property
    def estoque_atual(self):
        return sum([lote.quantidade for lote in self.lotes.filter(ativo=True)])
    
    @property
    def estoque_baixo(self):
        return self.estoque_atual <= self.estoque_minimo
    
    def save(self, *args, **kwargs):
        if self.preco_custo and self.preco_venda:
            self.margem_lucro = ((self.preco_venda - self.preco_custo) / self.preco_custo) * 100
        super().save(*args, **kwargs)


class Lote(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE, related_name='lotes')
    numero_lote = models.CharField(max_length=50)
    data_fabricacao = models.DateField()
    data_validade = models.DateField()
    quantidade_inicial = models.PositiveIntegerField()
    quantidade = models.PositiveIntegerField()
    preco_custo_lote = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'lote'
        verbose_name = 'Lote'
        verbose_name_plural = 'Lotes'
        unique_together = [['produto', 'numero_lote']]
        ordering = ['data_validade']
    
    def __str__(self):
        return f"{self.produto.nome} - Lote: {self.numero_lote}"
    
    @property
    def vencido(self):
        from django.utils import timezone
        return self.data_validade < timezone.now().date()
    
    @property
    def vence_em_30_dias(self):
        from django.utils import timezone
        from datetime import timedelta
        return self.data_validade <= (timezone.now().date() + timedelta(days=30))


class MovimentacaoEstoque(models.Model):
    TIPO_MOVIMENTACAO_CHOICES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
        ('ajuste', 'Ajuste'),
        ('perda', 'Perda'),
        ('venda', 'Venda'),
        ('devolucao', 'Devolução'),
    ]
    
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE, blank=True, null=True)
    tipo_movimentacao = models.CharField(max_length=20, choices=TIPO_MOVIMENTACAO_CHOICES)
    quantidade = models.IntegerField()  # Pode ser negativo para saídas
    quantidade_anterior = models.PositiveIntegerField()
    quantidade_atual = models.PositiveIntegerField()
    motivo = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT)
    data_movimentacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'movimentacao_estoque'
        verbose_name = 'Movimentação de Estoque'
        verbose_name_plural = 'Movimentações de Estoque'
        ordering = ['-data_movimentacao']
    
    def __str__(self):
        return f"{self.produto.nome} - {self.get_tipo_movimentacao_display()} - {self.quantidade}"
