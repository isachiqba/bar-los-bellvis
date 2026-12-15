from django.contrib import admin
from django.utils.html import format_html

from .models import Categoria, Producto


class ProductoInline(admin.TabularInline):
    model = Producto
    extra = 1


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'orden']
    list_editable = ['orden']
    inlines = [ProductoInline]


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['miniatura', 'nombre', 'categoria', 'precio', 'precio_medio', 'orden', 'disponible']
    list_display_links = ['miniatura', 'nombre']
    list_filter = ['categoria', 'disponible']
    list_editable = ['precio', 'precio_medio', 'orden', 'disponible']
    search_fields = ['nombre']

    @admin.display(description='foto')
    def miniatura(self, obj):
        if not obj.imagen:
            return '—'
        return format_html('<img src="{}" style="height:40px;border-radius:4px">', obj.imagen.url)
