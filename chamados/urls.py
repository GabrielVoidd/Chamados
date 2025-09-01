from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers
from .views import StatusViewSet, CategoriaViewSet, ChamadoViewSet, ComentarioViewSet

router = DefaultRouter()
router.register(r'status', StatusViewSet)
router.register(r'categorias', CategoriaViewSet)
router.register(r'chamados', ChamadoViewSet)
# router.register(r'comentarios', ComentarioViewSet)

# Aninhamento da rota existente em router
# Uso do lookup para encontrar o ID do chamado na URL
comentarios_router = routers.NestedSimpleRouter(router, r'chamados', lookup='chamado')

# /chamados/ e /chamados/{chamado_ID}/comentarios/
comentarios_router.register(r'comentarios', ComentarioViewSet, basename='comentarios')

urlpatterns = [
    path('', include(router.urls + comentarios_router.urls)),
]
