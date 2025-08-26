from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto, Categoria, Fornecedor, Entrada, Saida
from .forms import ProdutoForm, CategoriaForm, FornecedorForm, EntradaForm, SaidaForm

# ================== DASHBOARD ==================
def dashboard(request):
    produtos = Produto.objects.all()
    entradas = Entrada.objects.order_by('-data')[:5]
    saidas = Saida.objects.order_by('-data')[:5]
    produtos_baixo = Produto.objects.filter(quantidade__lt=5)
    return render(request, 'dashboard.html', {
        'total_produtos': produtos.count(),
        'produtos_baixo': produtos_baixo,
        'ultimas_entradas': entradas,
        'ultimas_saidas': saidas,
    })


# ================== PRODUTOS ==================
def listar_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos/listar.html', {'produtos': produtos})

def criar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_produtos')
    else:
        form = ProdutoForm()
    return render(request, 'produtos/form.html', {'form': form})

def editar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('listar_produtos')
    else:
        form = ProdutoForm(instance=produto)
    return render(request, 'produtos/form.html', {'form': form})

def excluir_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    produto.delete()
    return redirect('listar_produtos')


# ================== CATEGORIAS ==================
def listar_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'categorias/listar.html', {'categorias': categorias})

def criar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'categorias/form.html', {'form': form})

def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, 'categorias/form.html', {'form': form})

def excluir_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    categoria.delete()
    return redirect('listar_categorias')


# ================== FORNECEDORES ==================
def listar_fornecedores(request):
    fornecedores = Fornecedor.objects.all()
    return render(request, 'fornecedores/listar.html', {'fornecedores': fornecedores})

def criar_fornecedor(request):
    if request.method == 'POST':
        form = FornecedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_fornecedores')
    else:
        form = FornecedorForm()
    return render(request, 'fornecedores/form.html', {'form': form})

def editar_fornecedor(request, id):
    fornecedor = get_object_or_404(Fornecedor, id=id)
    if request.method == 'POST':
        form = FornecedorForm(request.POST, instance=fornecedor)
        if form.is_valid():
            form.save()
            return redirect('listar_fornecedores')
    else:
        form = FornecedorForm(instance=fornecedor)
    return render(request, 'fornecedores/form.html', {'form': form})

def excluir_fornecedor(request, id):
    fornecedor = get_object_or_404(Fornecedor, id=id)
    fornecedor.delete()
    return redirect('listar_fornecedores')


# ================== ENTRADAS ==================
def listar_entradas(request):
    entradas = Entrada.objects.all()
    return render(request, 'entradas/listar.html', {'entradas': entradas})

def criar_entrada(request):
    if request.method == 'POST':
        form = EntradaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_entradas')
    else:
        form = EntradaForm()
    return render(request, 'entradas/form.html', {'form': form})


# ================== SAÍDAS ==================
def listar_saidas(request):
    saidas = Saida.objects.all()
    return render(request, 'saidas/listar.html', {'saidas': saidas})

def criar_saida(request):
    if request.method == 'POST':
        form = SaidaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_saidas')
    else:
        form = SaidaForm()
    return render(request, 'saidas/form.html', {'form': form})


# ================== RELATÓRIOS ==================
def relatorio_estoque_baixo(request):
    produtos_baixo = Produto.objects.filter(quantidade__lt=5)
    return render(request, 'relatorios/estoque_baixo.html', {'produtos_baixo': produtos_baixo})

def relatorio_movimentacoes(request):
    entradas = Entrada.objects.all()
    saidas = Saida.objects.all()
    return render(request, 'relatorios/movimentacoes.html', {
        'entradas': entradas,
        'saidas': saidas
    })

from django.shortcuts import render

def index(request):
    return render(request, 'estoque/index.html')
def dashboard(request):
    return render(request, 'estoque/dashboard.html')

