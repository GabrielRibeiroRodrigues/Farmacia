from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class ConfiguracaoSistema(models.Model):
    chave = models.CharField(max_length=100, unique=True)
    valor = models.TextField()
    descricao = models.CharField(max_length=200, blank=True, null=True)
    tipo_dados = models.CharField(
        max_length=20, 
        choices=[
            ('string', 'Texto'),
            ('integer', 'Número Inteiro'),
            ('decimal', 'Número Decimal'),
            ('boolean', 'Verdadeiro/Falso'),
            ('json', 'JSON'),
        ],
        default='string'
    )
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'configuracao_sistema'
        verbose_name = 'Configuração do Sistema'
        verbose_name_plural = 'Configurações do Sistema'
        ordering = ['chave']
    
    def __str__(self):
        return f"{self.chave} = {self.valor}"


class LogSistema(models.Model):
    NIVEL_CHOICES = [
        ('info', 'Informação'),
        ('warning', 'Aviso'),
        ('error', 'Erro'),
        ('critical', 'Crítico'),
    ]
    
    usuario = models.ForeignKey(User, on_delete=models.PROTECT, blank=True, null=True)
    nivel = models.CharField(max_length=20, choices=NIVEL_CHOICES)
    acao = models.CharField(max_length=100)
    descricao = models.TextField()
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    dados_adicionais = models.JSONField(blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'log_sistema'
        verbose_name = 'Log do Sistema'
        verbose_name_plural = 'Logs do Sistema'
        ordering = ['-data_criacao']
    
    def __str__(self):
        return f"{self.nivel} - {self.acao} - {self.data_criacao}"


class BackupSistema(models.Model):
    STATUS_CHOICES = [
        ('iniciado', 'Iniciado'),
        ('concluido', 'Concluído'),
        ('erro', 'Erro'),
    ]
    
    nome_arquivo = models.CharField(max_length=200)
    tamanho_arquivo = models.BigIntegerField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='iniciado')
    erro_mensagem = models.TextField(blank=True, null=True)
    usuario_solicitante = models.ForeignKey(User, on_delete=models.PROTECT)
    data_inicio = models.DateTimeField(auto_now_add=True)
    data_conclusao = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'backup_sistema'
        verbose_name = 'Backup do Sistema'
        verbose_name_plural = 'Backups do Sistema'
        ordering = ['-data_inicio']
    
    def __str__(self):
        return f"Backup {self.nome_arquivo} - {self.get_status_display()}"
