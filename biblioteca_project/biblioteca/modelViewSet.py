from rest_framework import viewsets
from .models import Autor, Libro, Resena
from .serializers import AutorSerializer, LibroSerializer, ResenaSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter


class AutorViewSet(viewsets.ModelViewSet):
    queryset = Autor.objects.all()
    serializer_class = AutorSerializer
    # Definimos los mecanismos de filtrado y ordenamiento
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    # Definimos campos para filtrar usando el nombre del autor y la fnacionalidad.
    filterset_fields = ['nombre', 'nacionalidad']
     # Definimos campos para ordenar usando el nombre del autor y la fnacionalidad.
    ordering_fields = ['nombre', 'nacionalidad']

    def get_queryset(self):
        queryset = Autor.objects.all()
        nacionalidad = self.request.query_params.get('nacionalidad')
        if nacionalidad:
            queryset = queryset.filter(nacionalidad__icontains=nacionalidad)
        return queryset.order_by('nombre')


class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all()
    serializer_class = LibroSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['autor__nombre', 'fecha_publicacion'] 
    ordering_fields = ['titulo', 'fecha_publicacion']

    # Ruta personalizada que devuelve el promedio de calificaciones de un libro
    @action(detail=True, methods=['get'])
    def calificacion_aprox(self, request, pk=None):
        # Obtiene el libro según el id (pk) de la URL
        libro = self.get_object()
        # Calcula el promedio de las calificaciones de sus reseñas
        aprox = libro.resenas.aggregate(rating_aprox=Avg('calificacion'))['calificacion_aprox']
        # Devuelve el resultado en formato JSON
        return Response({'calificacion_aprox': aprox})

    def get_queryset(self):  
        queryset = Libro.objects.all()
        reciente = self.request.query_params.get('reciente')
        if reciente:
            return queryset.order_by('-fecha_publicacion')[:10]
        return queryset


class ResenaViewSet(viewsets.ModelViewSet):
    queryset = Resena.objects.all()
    serializer_class = ResenaSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['calificacion']
    ordering_fields = ['fecha']

    def get_queryset(self):
        # Solo muestra reseñas con calificación mayor o igual a 3
        return Resena.objects.filter(calificacion__gte=3)
