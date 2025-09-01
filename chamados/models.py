from django.db import models
from django.contrib.auth.models import User, AbstractUser
from gestao_chamados import settings


class Status(models.Model):
    nome = models.CharField(max_length=50, unique=True, help_text='Ex: Aberto, Em Andamento, Resolvido')

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = 'Status'
        verbose_name_plural = 'Status'
        ordering = ['nome']


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True, help_text='Ex: Hardware, Software, Rede')
    # UNIQUE, somente um Aberto deve existir ao fazer o cadastro

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'


class Chamado(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    solicitante_nome = models.CharField(max_length=150, help_text='Nome de quem abriu o chamado')
    solicitante_email = models.EmailField(help_text='Email para contato do solicitante')
    data_abertura = models.DateTimeField(auto_now_add=True)
    status = models.ForeignKey(Status, on_delete=models.PROTECT, related_name='chamado')
    # PROTECT, ao apagar um chamado, o status não será apagado
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='chamado')
    # PROTECT, ao apagar um chamado, a categoria não será apagada

    def __str__(self):
        return f'{self.id} - {self.titulo}'

    class Meta:
        ordering = ['-data_abertura']


class Comentario(models.Model):
    chamado = models.ForeignKey(Chamado, on_delete=models.CASCADE, help_text='comentario', related_name='comentarios')
    # CASCADE, se um chamado for excluído, todos os seus comentários também o serão
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, help_text='Técnico responsável pelo chamado')
    # CASCADE, se determinado perfil de técnico for excluido, seus comentários também o serão
    texto = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comentário em {self.chamado.titulo} por {self.autor.username}'

    class Meta:
        ordering = ['data_criacao']


class User(AbstractUser):
    is_technician = models.BooleanField(default=False)
