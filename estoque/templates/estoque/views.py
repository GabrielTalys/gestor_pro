from django.shortcuts import render

def index(request):
    return render(request, 'estoque/index.html')

def listar_produtos(request):
    return render(request, 'estoque/listar_produtos.html')