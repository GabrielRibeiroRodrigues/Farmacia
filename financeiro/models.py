from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class ContasPagar(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('pago', 'Pago'),
        ('vencido', 'Vencido'),
        ('cancelado', 'Cancelado'),
    ]
    
    fornecedor = models.ForeignKey('produtos.Fornecedor', on_delete=models.PROTECT)
    descricao = models.CharField(max_length=200)
    numero_documento = models.CharField(max_length=50, blank=True, null=True)
    valor = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    data_vencimento = models.DateField()
    data_pagamento = models.DateField(blank=True, null=True)
    valor_pago = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    juros = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    multa = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    observacoes = models.TextField(blank=True, null=True)
    usuario_pagamento = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT, blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'contas_pagar'
        verbose_name = 'Conta a Pagar'
        verbose_name_plural = 'Contas a Pagar'
        ordering = ['data_vencimento']
    
    def __str__(self):
        return f"{self.fornecedor.nome} - {self.descricao} - R$ {self.valor}"


class ContasReceber(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('recebido', 'Recebido'),
        ('vencido', 'Vencido'),
        ('cancelado', 'Cancelado'),
    ]
    
    cliente = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT)
    venda = models.ForeignKey('vendas.Venda', on_delete=models.CASCADE, blank=True, null=True)
    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    data_vencimento = models.DateField()
    data_recebimento = models.DateField(blank=True, null=True)
    valor_recebido = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    juros = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    multa = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    observacoes = models.TextField(blank=True, null=True)
    usuario_recebimento = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT, blank=True, null=True, related_name='recebimentos')
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'contas_receber'
        verbose_name = 'Conta a Receber'
        verbose_name_plural = 'Contas a Receber'
        ordering = ['data_vencimento']
    
    def __str__(self):
        return f"{self.cliente.username} - {self.descricao} - R$ {self.valor}"


class FluxoCaixa(models.Model):
    TIPO_OPERACAO_CHOICES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]
    
    CATEGORIA_CHOICES = [
        ('venda', 'Venda'),
        ('compra', 'Compra'),
        ('despesa', 'Despesa'),
        ('receita', 'Receita'),
        ('transferencia', 'Transferência'),
        ('ajuste', 'Ajuste'),
    ]
    
    tipo_operacao = models.CharField(max_length=20, choices=TIPO_OPERACAO_CHOICES)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES)
    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    data_operacao = models.DateTimeField()
    venda = models.ForeignKey('vendas.Venda', on_delete=models.CASCADE, blank=True, null=True)
    conta_pagar = models.ForeignKey(ContasPagar, on_delete=models.CASCADE, blank=True, null=True)
    conta_receber = models.ForeignKey(ContasReceber, on_delete=models.CASCADE, blank=True, null=True)
    usuario = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT)
    observacoes = models.TextField(blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'fluxo_caixa'
        verbose_name = 'Fluxo de Caixa'
        verbose_name_plural = 'Fluxo de Caixa'
        ordering = ['-data_operacao']
    
    def __str__(self):
        return f"{self.get_tipo_operacao_display()} - {self.descricao} - R$ {self.valor}"


class RelatorioVendas(models.Model):
    TIPO_PERIODO_CHOICES = [
        ('diario', 'Diário'),
        ('semanal', 'Semanal'),
        ('mensal', 'Mensal'),
        ('anual', 'Anual'),
        ('personalizado', 'Personalizado'),
    ]
    
    nome = models.CharField(max_length=200)
    tipo_periodo = models.CharField(max_length=20, choices=TIPO_PERIODO_CHOICES)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    total_vendas = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_produtos_vendidos = models.PositiveIntegerField(default=0)
    total_clientes = models.PositiveIntegerField(default=0)
    lucro_bruto = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    lucro_liquido = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    ticket_medio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    usuario_gerador = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT)
    data_geracao = models.DateTimeField(auto_now_add=True)
    observacoes = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'relatorio_vendas'
        verbose_name = 'Relatório de Vendas'
        verbose_name_plural = 'Relatórios de Vendas'
        ordering = ['-data_geracao']
    
    def __str__(self):
        return f"{self.nome} - {self.data_inicio} a {self.data_fim}"


class MetaVendas(models.Model):
    TIPO_META_CHOICES = [
        ('mensal', 'Mensal'),
        ('trimestral', 'Trimestral'),
        ('semestral', 'Semestral'),
        ('anual', 'Anual'),
    ]
    
    nome = models.CharField(max_length=200)
    tipo_meta = models.CharField(max_length=20, choices=TIPO_META_CHOICES)
    valor_meta = models.DecimalField(max_digits=15, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    data_inicio = models.DateField()
    data_fim = models.DateField()
    valor_atual = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    percentual_atingido = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    usuario_responsavel = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT, blank=True, null=True)
    ativo = models.BooleanField(default=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'meta_vendas'
        verbose_name = 'Meta de Vendas'
        verbose_name_plural = 'Metas de Vendas'
        ordering = ['-data_criacao']
    
    def __str__(self):
        return f"{self.nome} - R$ {self.valor_meta}"
    
    def save(self, *args, **kwargs):
        if self.valor_meta > 0:
            self.percentual_atingido = (self.valor_atual / self.valor_meta) * 100
        super().save(*args, **kwargs)
