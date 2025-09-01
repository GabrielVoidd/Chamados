# Conversão dos modelos para JSON

from rest_framework import serializers
from .models import Status, Categoria, Comentario, Chamado
from django.contrib.auth.models import User


class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = '__all__'


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class ComentarioSerializer(serializers.ModelSerializer):
    # Mostra o username do autor em vez do ID
    autor = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Comentario
        fields = ['id', 'texto', 'autor', 'data_criacao']
        read_only_fields = ['chamado']


class ChamadoSerializer(serializers.ModelSerializer):
    # Uso dos serializers aninhados para leitura (GET)
    status = StatusSerializer(read_only=True)
    categoria = CategoriaSerializer(read_only=True)
    comentarios = ComentarioSerializer(read_only=True, many=True)

    # Uso de um campo simples para escrita (POST, PUT)
    status_id = serializers.PrimaryKeyRelatedField(
        queryset=Status.objects.all(),
        source='status',
        write_only=True
    )
    categoria_id = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(),
        source='categoria',
        write_only=True
    )

    class Meta:
        model = Chamado
        fields = ['id', 'titulo', 'descricao', 'solicitante_nome', 'solicitante_email', 'data_abertura', 'status',
                  'categoria', 'status_id', 'categoria_id', 'comentarios']
        read_only_fields = ['data_abertura', 'comentarios']
