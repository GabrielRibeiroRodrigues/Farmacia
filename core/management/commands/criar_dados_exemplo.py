from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from decimal import Decimal
import random
from datetime import date, timedelta

from usuarios.models import Usuario, PerfilFuncionario, PerfilCliente
from produtos.models import Categoria, Fornecedor, Produto, Lote
from vendas.models import Venda, ItemVenda, Pagamento, NotaFiscal
from financeiro.models import FluxoCaixa
from delivery.models import AreaEntrega, Promocao

User = get_user_model()


class Command(BaseCommand):
    help = 'Popula o banco de dados com dados de exemplo para teste'

    def handle(self, *args, **options):
        self.stdout.write('Criando dados de exemplo...')
        
        # Criar categorias
        categorias = [
            {'nome': 'Medicamentos', 'descricao': 'Medicamentos diversos'},
            {'nome': 'Cosméticos', 'descricao': 'Produtos de beleza e cuidado'},
            {'nome': 'Higiene', 'descricao': 'Produtos de higiene pessoal'},
            {'nome': 'Suplementos', 'descricao': 'Vitaminas e suplementos'},
            {'nome': 'Bebês', 'descricao': 'Produtos para bebês'},
        ]
        
        for cat_data in categorias:
            categoria, created = Categoria.objects.get_or_create(
                nome=cat_data['nome'],
                defaults=cat_data
            )
            if created:
                self.stdout.write(f'Categoria criada: {categoria.nome}')
        
        # Criar fornecedores
        fornecedores = [
            {
                'nome': 'Laboratórios ABC Ltda',
                'cnpj': '11.222.333/0001-44',
                'email': 'contato@lababc.com',
                'telefone': '(11) 3333-4444',
                'cidade': 'São Paulo',
                'estado': 'SP'
            },
            {
                'nome': 'Farmacêutica XYZ S.A.',
                'cnpj': '22.333.444/0001-55',
                'email': 'vendas@farmxyz.com',
                'telefone': '(11) 5555-6666',
                'cidade': 'Rio de Janeiro',
                'estado': 'RJ'
            },
            {
                'nome': 'Distribuidora MedPharma',
                'cnpj': '33.444.555/0001-66',
                'email': 'pedidos@medpharma.com',
                'telefone': '(11) 7777-8888',
                'cidade': 'Belo Horizonte',
                'estado': 'MG'
            }
        ]
        
        for forn_data in fornecedores:
            fornecedor, created = Fornecedor.objects.get_or_create(
                cnpj=forn_data['cnpj'],
                defaults=forn_data
            )
            if created:
                self.stdout.write(f'Fornecedor criado: {fornecedor.nome}')
        
        # Criar produtos
        produtos_dados = [
            {
                'codigo_barras': '7891234567890',
                'nome': 'Dipirona 500mg',
                'categoria': 'Medicamentos',
                'fornecedor': 'Laboratórios ABC Ltda',
                'tipo_produto': 'medicamento',
                'classificacao': 'livre',
                'preco_custo': Decimal('2.50'),
                'preco_venda': Decimal('8.90'),
                'estoque_minimo': 50,
                'estoque_maximo': 200,
            },
            {
                'codigo_barras': '7891234567891',
                'nome': 'Paracetamol 750mg',
                'categoria': 'Medicamentos',
                'fornecedor': 'Farmacêutica XYZ S.A.',
                'tipo_produto': 'medicamento',
                'classificacao': 'livre',
                'preco_custo': Decimal('3.20'),
                'preco_venda': Decimal('12.50'),
                'estoque_minimo': 30,
                'estoque_maximo': 150,
            },
            {
                'codigo_barras': '7891234567892',
                'nome': 'Shampoo Anticaspa',
                'categoria': 'Higiene',
                'fornecedor': 'Distribuidora MedPharma',
                'tipo_produto': 'higiene',
                'classificacao': 'livre',
                'preco_custo': Decimal('8.90'),
                'preco_venda': Decimal('24.90'),
                'estoque_minimo': 20,
                'estoque_maximo': 100,
            },
            {
                'codigo_barras': '7891234567893',
                'nome': 'Vitamina C 1000mg',
                'categoria': 'Suplementos',
                'fornecedor': 'Laboratórios ABC Ltda',
                'tipo_produto': 'suplemento',
                'classificacao': 'livre',
                'preco_custo': Decimal('15.50'),
                'preco_venda': Decimal('35.90'),
                'estoque_minimo': 25,
                'estoque_maximo': 80,
            }
        ]
        
        for prod_data in produtos_dados:
            categoria = Categoria.objects.get(nome=prod_data['categoria'])
            fornecedor = Fornecedor.objects.get(nome=prod_data['fornecedor'])
            
            produto, created = Produto.objects.get_or_create(
                codigo_barras=prod_data['codigo_barras'],
                defaults={
                    'nome': prod_data['nome'],
                    'categoria': categoria,
                    'fornecedor': fornecedor,
                    'tipo_produto': prod_data['tipo_produto'],
                    'classificacao': prod_data['classificacao'],
                    'preco_custo': prod_data['preco_custo'],
                    'preco_venda': prod_data['preco_venda'],
                    'estoque_minimo': prod_data['estoque_minimo'],
                    'estoque_maximo': prod_data['estoque_maximo'],
                }
            )
            
            if created:
                self.stdout.write(f'Produto criado: {produto.nome}')
                
                # Criar lote para o produto
                lote = Lote.objects.create(
                    produto=produto,
                    numero_lote=f'LOTE{random.randint(1000, 9999)}',
                    data_fabricacao=date.today() - timedelta(days=random.randint(30, 180)),
                    data_validade=date.today() + timedelta(days=random.randint(365, 1095)),
                    quantidade_inicial=random.randint(50, 200),
                    quantidade=random.randint(10, 100),
                    preco_custo_lote=prod_data['preco_custo']
                )
                self.stdout.write(f'Lote criado: {lote.numero_lote}')
        
        # Criar usuários funcionários
        funcionarios = [
            {
                'username': 'funcionario1',
                'email': 'funcionario1@farmacia.com',
                'first_name': 'Maria',
                'last_name': 'Silva',
                'password': 'func123',
                'tipo_usuario': 'funcionario',
                'cargo': 'Farmacêutico',
                'salario': Decimal('4500.00')
            },
            {
                'username': 'funcionario2',
                'email': 'funcionario2@farmacia.com',
                'first_name': 'João',
                'last_name': 'Santos',
                'password': 'func123',
                'tipo_usuario': 'funcionario',
                'cargo': 'Atendente',
                'salario': Decimal('2800.00')
            }
        ]
        
        for func_data in funcionarios:
            usuario, created = Usuario.objects.get_or_create(
                username=func_data['username'],
                defaults={
                    'email': func_data['email'],
                    'first_name': func_data['first_name'],
                    'last_name': func_data['last_name'],
                    'tipo_usuario': func_data['tipo_usuario'],
                }
            )
            
            if created:
                usuario.set_password(func_data['password'])
                usuario.save()
                self.stdout.write(f'Funcionário criado: {usuario.username}')
                
                # Criar perfil do funcionário
                PerfilFuncionario.objects.create(
                    usuario=usuario,
                    cargo=func_data['cargo'],
                    salario=func_data['salario'],
                    data_admissao=date.today() - timedelta(days=random.randint(30, 365))
                )
        
        # Criar usuários clientes
        clientes = [
            {
                'username': 'cliente1',
                'email': 'cliente1@email.com',
                'first_name': 'Ana',
                'last_name': 'Costa',
                'password': 'cliente123',
                'tipo_usuario': 'cliente',
            },
            {
                'username': 'cliente2',
                'email': 'cliente2@email.com',
                'first_name': 'Pedro',
                'last_name': 'Oliveira',
                'password': 'cliente123',
                'tipo_usuario': 'cliente',
            }
        ]
        
        for cli_data in clientes:
            usuario, created = Usuario.objects.get_or_create(
                username=cli_data['username'],
                defaults={
                    'email': cli_data['email'],
                    'first_name': cli_data['first_name'],
                    'last_name': cli_data['last_name'],
                    'tipo_usuario': cli_data['tipo_usuario'],
                }
            )
            
            if created:
                usuario.set_password(cli_data['password'])
                usuario.save()
                self.stdout.write(f'Cliente criado: {usuario.username}')
                
                # Criar perfil do cliente
                PerfilCliente.objects.create(
                    usuario=usuario,
                    total_compras=Decimal('0.00'),
                    credito_disponivel=Decimal('100.00')
                )
        
        # Criar áreas de entrega
        areas = [
            {
                'nome': 'Centro',
                'cep_inicio': '01000000',
                'cep_fim': '01999999',
                'taxa_entrega': Decimal('5.00'),
                'tempo_entrega_min': 30,
                'tempo_entrega_max': 60,
            },
            {
                'nome': 'Zona Sul',
                'cep_inicio': '04000000',
                'cep_fim': '04999999',
                'taxa_entrega': Decimal('8.00'),
                'tempo_entrega_min': 45,
                'tempo_entrega_max': 90,
            }
        ]
        
        for area_data in areas:
            area, created = AreaEntrega.objects.get_or_create(
                nome=area_data['nome'],
                defaults=area_data
            )
            if created:
                self.stdout.write(f'Área de entrega criada: {area.nome}')
        
        # Tornar o admin como admin
        try:
            admin_user = Usuario.objects.get(username='admin')
            admin_user.tipo_usuario = 'admin'
            admin_user.save()
            self.stdout.write('Usuário admin configurado como administrador')
        except Usuario.DoesNotExist:
            pass
        
        self.stdout.write(
            self.style.SUCCESS('Dados de exemplo criados com sucesso!')
        )
        
        self.stdout.write('\n=== INFORMAÇÕES DE LOGIN ===')
        self.stdout.write('Admin: admin / admin123')
        self.stdout.write('Funcionário 1: funcionario1 / func123')
        self.stdout.write('Funcionário 2: funcionario2 / func123')
        self.stdout.write('Cliente 1: cliente1 / cliente123')
        self.stdout.write('Cliente 2: cliente2 / cliente123')
