from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Status, Categoria, Chamado, Comentario, User

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ['id', 'nome']

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nome']

# Visualização dos comentarios diretamente na página no chamado (admin.TabularInline)
class ComentarioInline(admin.TabularInline):
    model = Comentario
    extra = 1 # Quantidade de formulários em branco mostrados
    readonly_fields = ['autor', 'data_criacao']

@admin.register(Chamado)
class ChamadoAdmin(admin.ModelAdmin):
    list_display = ['id', 'titulo', 'solicitante_nome', 'status', 'categoria', 'data_abertura']
    list_filter = ['status', 'categoria', 'data_abertura']
    search_fields = ['titulo', 'descricao', 'solicitante_nome', 'solicitante_email']
    inlines = [ComentarioInline] # ao editar o chamado, seus comentários também aparecem para edição

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ['id', 'chamado', 'autor', 'data_criacao']
    list_filter = ['autor', 'data_criacao']
    search_fields = ['texto',]

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Status de Técnico', {'fields': ('is_technician',)}),
    )
    list_display = ['username', 'is_technician', 'is_staff', 'is_superuser', 'is_active']

