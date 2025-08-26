from django import forms
from .models import Produto, Categoria, Fornecedor, Entrada, Saida

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'categoria', 'fornecedor', 'quantidade']

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome']

class FornecedorForm(forms.ModelForm):
    class Meta:
        model = Fornecedor
        fields = ['cnpj', 'nome', 'telefone', 'endereco', 'tipo_produto']

class EntradaForm(forms.ModelForm):
    class Meta:
        model = Entrada
        fields = ['produto', 'fornecedor', 'quantidade']

class SaidaForm(forms.ModelForm):
    class Meta:
        model = Saida
        fields = ['produto', 'quantidade', 'motivo']
