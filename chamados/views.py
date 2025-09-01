from rest_framework import viewsets, permissions
from .models import Status, Categoria, Chamado, Comentario
from .serializers import StatusSerializer, CategoriaSerializer, ChamadoSerializer, ComentarioSerializer
from django.shortcuts import get_object_or_404


class IsTechnician(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_technician
        )


class ChamadoViewSet(viewsets.ModelViewSet):
    """"
    Qualquer um pode criar (POST) e ver um chamado específico (GET / id)
    Apenas os técnicos autenticados podem listar, atualizar ou deletar
    """
    # Faz uma consulta para o objeto princial, outra para os relacionamentos e depois junta na memória
    queryset = Chamado.objects.all().prefetch_related('comentarios')
    serializer_class = ChamadoSerializer

    def get_permissions(self):
        """"
        Define as permissões com base na ação (action)
        """
        if self.action in ['create','retrieve', 'list']:
            permission_classes = [permissions.IsAuthenticated]
        else:
            # Listar, atualizar e deletar requer autenticação de técnico
            permission_classes = [IsTechnician]
        return [permission() for permission in permission_classes]


class StatusViewSet(viewsets.ModelViewSet):
    """"API endpoint que permite que status sejam vistos e/ou editados por técnicos"""
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
    permission_classes = [IsTechnician]


class CategoriaViewSet(viewsets.ModelViewSet):
    """"API endpoint que permite que Categorias sejam vistas e/ou editadas por técnicos"""
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsTechnician]


class ComentarioViewSet(viewsets.ModelViewSet):
    """"API endpoint para os técnicos gerenciarem os comentários em um chamado"""
    serializer_class = ComentarioSerializer
    permission_classes = [IsTechnician]

    def get_queryset(self):
        """"Essa viewset deve retornar uma lista com todos os comentários pertencentes ao chamado determinado"""
        # chamado_pk vem do lookup=chamado + o sufico _pk
        chamado_pk = self.kwargs['chamado_pk']
        # chamado_id é a coluna do banco de dados dentro do model de Chamado
        return Comentario.objects.filter(chamado_id=chamado_pk)

    def perform_create(self, serializer):
        # Associa o técnico logado como o autor do comentário
        chamado_pk = self.kwargs['chamado_pk']
        chamado_instance = get_object_or_404(Chamado, pk=chamado_pk)
        serializer.save(autor=self.request.user, chamado=chamado_instance)
