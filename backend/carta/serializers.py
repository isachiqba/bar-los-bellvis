from rest_framework import serializers

from .models import Categoria, Producto


class ProductoSerializer(serializers.ModelSerializer):
    # Ruta relativa (/media/...) para que funcione a través del proxy de Vite; None si no hay foto
    imagen = serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = [
            'id', 'nombre', 'nombre_en', 'descripcion', 'descripcion_en',
            'precio', 'precio_medio', 'disponible', 'imagen',
        ]

    def get_imagen(self, obj):
        return obj.imagen.url if obj.imagen else None


class CategoriaSerializer(serializers.ModelSerializer):
    productos = serializers.SerializerMethodField()

    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'nombre_en', 'productos']

    def get_productos(self, obj):
        return ProductoSerializer(obj.productos.filter(disponible=True), many=True).data
