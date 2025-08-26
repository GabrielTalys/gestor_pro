from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Fornecedor(models.Model):
    cnpj = models.CharField(max_length=14, unique=True)
    nome = models.CharField(max_length=150)
    telefone = models.CharField(max_length=20)
    endereco = models.TextField()
    tipo_produto = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Produto(models.Model):
    nome = models.CharField(max_length=150)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedor, on_delete=models.CASCADE)
    quantidade = models.IntegerField(default=0)

    def __str__(self):
        return self.nome


class Entrada(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedor, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)
    quantidade = models.IntegerField()

    def save(self, *args, **kwargs):
        self.produto.quantidade += self.quantidade
        self.produto.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Entrada {self.quantidade} de {self.produto.nome}"


class Saida(models.Model):
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    data = models.DateTimeField(auto_now_add=True)
    quantidade = models.IntegerField()
    motivo = models.CharField(max_length=200, blank=True, null=True)

    def save(self, *args, **kwargs):
        self.produto.quantidade -= self.quantidade
        self.produto.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Saída {self.quantidade} de {self.produto.nome}"
