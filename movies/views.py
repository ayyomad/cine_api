from rest_framework.viewsets import ModelViewSet
from .models import Movie
from .serializers import MovieSerializer
from .permissions import IsOwnerOrReadOnly

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

class MovieViewSet(ModelViewSet):
    
    # queryset = Movie.objects.all()
    # queryset = Movie.objects.select_related("owner")
    queryset = Movie.objects.select_related("owner").prefetch_related("reviews")
    serializer_class = MovieSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    filterset_fields = ["genre", "release_year"]

    search_fields = ["title", "description"]  
    ordering_fields = [
        "title",
        "release_year",
        "created_at"
    ]  

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


