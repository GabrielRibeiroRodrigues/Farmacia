from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Venda(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('processando', 'Processando'),
        ('pago', 'Pago'),
        ('enviado', 'Enviado'),
        ('entregue', 'Entregue'),
        ('cancelado', 'Cancelado'),
    ]
    
    TIPO_VENDA_CHOICES = [
        ('balcao', 'Balcão'),
        ('delivery', 'Delivery'),
        ('retirada', 'Retirada'),
    ]
    
    numero_venda = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT, related_name='vendas')
    funcionario = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT, related_name='vendas_atendidas')
    tipo_venda = models.CharField(max_length=20, choices=TIPO_VENDA_CHOICES, default='balcao')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    taxa_entrega = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    observacoes = models.TextField(blank=True, null=True)
    data_venda = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'venda'
        verbose_name = 'Venda'
        verbose_name_plural = 'Vendas'
        ordering = ['-data_venda']
    
    def __str__(self):
        return f"Venda #{self.numero_venda} - {self.cliente.username}"
    
    def save(self, *args, **kwargs):
        if not self.numero_venda:
            # Gerar número sequencial da venda
            ultimo_numero = Venda.objects.aggregate(models.Max('id'))['id__max'] or 0
            self.numero_venda = f"V{ultimo_numero + 1:06d}"
        
        # Calcular total
        self.total = self.subtotal - self.desconto + self.taxa_entrega
        super().save(*args, **kwargs)


class ItemVenda(models.Model):
    venda = models.ForeignKey(Venda, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey('produtos.Produto', on_delete=models.PROTECT)
    lote = models.ForeignKey('produtos.Lote', on_delete=models.PROTECT, blank=True, null=True)
    quantidade = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    desconto_item = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        db_table = 'item_venda'
        verbose_name = 'Item de Venda'
        verbose_name_plural = 'Itens de Venda'
    
    def __str__(self):
        return f"{self.produto.nome} - Qtd: {self.quantidade}"
    
    def save(self, *args, **kwargs):
        self.subtotal = (self.quantidade * self.preco_unitario) - self.desconto_item
        super().save(*args, **kwargs)


class Pagamento(models.Model):
    FORMA_PAGAMENTO_CHOICES = [
        ('dinheiro', 'Dinheiro'),
        ('pix', 'PIX'),
        ('debito', 'Cartão de Débito'),
        ('credito', 'Cartão de Crédito'),
        ('boleto', 'Boleto'),
        ('cheque', 'Cheque'),
    ]
    
    STATUS_PAGAMENTO_CHOICES = [
        ('pendente', 'Pendente'),
        ('processando', 'Processando'),
        ('aprovado', 'Aprovado'),
        ('recusado', 'Recusado'),
        ('cancelado', 'Cancelado'),
    ]
    
    venda = models.ForeignKey(Venda, on_delete=models.CASCADE, related_name='pagamentos')
    forma_pagamento = models.CharField(max_length=20, choices=FORMA_PAGAMENTO_CHOICES)
    valor = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    status = models.CharField(max_length=20, choices=STATUS_PAGAMENTO_CHOICES, default='pendente')
    codigo_transacao = models.CharField(max_length=100, blank=True, null=True)
    data_pagamento = models.DateTimeField(auto_now_add=True)
    data_confirmacao = models.DateTimeField(blank=True, null=True)
    observacoes = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'pagamento'
        verbose_name = 'Pagamento'
        verbose_name_plural = 'Pagamentos'
        ordering = ['-data_pagamento']
    
    def __str__(self):
        return f"Pagamento {self.get_forma_pagamento_display()} - R$ {self.valor}"


class NotaFiscal(models.Model):
    STATUS_NF_CHOICES = [
        ('rascunho', 'Rascunho'),
        ('emitida', 'Emitida'),
        ('cancelada', 'Cancelada'),
    ]
    
    venda = models.OneToOneField(Venda, on_delete=models.CASCADE, related_name='nota_fiscal')
    numero_nf = models.CharField(max_length=20, unique=True)
    serie = models.CharField(max_length=5, default='001')
    chave_acesso = models.CharField(max_length=50, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_NF_CHOICES, default='rascunho')
    valor_produtos = models.DecimalField(max_digits=10, decimal_places=2)
    valor_desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    valor_frete = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    base_calculo_icms = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    valor_icms = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    observacoes = models.TextField(blank=True, null=True)
    data_emissao = models.DateTimeField(auto_now_add=True)
    data_cancelamento = models.DateTimeField(blank=True, null=True)
    motivo_cancelamento = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'nota_fiscal'
        verbose_name = 'Nota Fiscal'
        verbose_name_plural = 'Notas Fiscais'
        ordering = ['-data_emissao']
    
    def __str__(self):
        return f"NF-e {self.numero_nf} - {self.venda.numero_venda}"
    
    def save(self, *args, **kwargs):
        if not self.numero_nf:
            # Gerar número sequencial da NF-e
            ultimo_numero = NotaFiscal.objects.aggregate(models.Max('id'))['id__max'] or 0
            self.numero_nf = f"{ultimo_numero + 1:09d}"
        super().save(*args, **kwargs)


class Receita(models.Model):
    TIPO_RECEITA_CHOICES = [
        ('comum', 'Receita Comum'),
        ('controlado', 'Receita de Controlado'),
        ('especial', 'Receita Especial'),
    ]
    
    STATUS_CHOICES = [
        ('valida', 'Válida'),
        ('vencida', 'Vencida'),
        ('utilizada', 'Utilizada'),
    ]
    
    venda = models.ForeignKey(Venda, on_delete=models.CASCADE, related_name='receitas')
    numero_receita = models.CharField(max_length=50)
    tipo_receita = models.CharField(max_length=20, choices=TIPO_RECEITA_CHOICES)
    medico_crm = models.CharField(max_length=20)
    medico_nome = models.CharField(max_length=200)
    paciente_nome = models.CharField(max_length=200)
    data_prescricao = models.DateField()
    data_validade = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='valida')
    observacoes = models.TextField(blank=True, null=True)
    imagem_receita = models.ImageField(upload_to='receitas/', blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'receita'
        verbose_name = 'Receita'
        verbose_name_plural = 'Receitas'
        ordering = ['-data_criacao']
    
    def __str__(self):
        return f"Receita {self.numero_receita} - {self.paciente_nome}"
