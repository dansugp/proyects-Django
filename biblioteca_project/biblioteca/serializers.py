from rest_framework import serializers
from .models import *

# Serializer para el modelo Autor
class AutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autor
        fields = '__all__'  # incluye todos los campos del modelo


# Serializer para el modelo Libro
class LibroSerializer(serializers.ModelSerializer):
    # Campo calculado (no existe en el modelo)
    # Se obtiene mediante el método get_recent_views()
    recent_views = serializers.SerializerMethodField()

    # Muestra el nombre del autor sin necesidad de anidar el modelo completo
    autor_name = serializers.ReadOnlyField(source='autor.nombre')

    def get_recent_views(self, obj):
        # Devuelve las 5 reseñas más recientes del libro
        reviews = obj.resenas.order_by('-fecha')[:5]
        return ResenaSerializer(reviews, many=True).data

    class Meta:
        model = Libro
        fields = '__all__'


# Serializer para el modelo Resena
class ResenaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resena
        fields = '__all__'
