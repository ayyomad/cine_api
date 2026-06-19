from rest_framework.viewsets import ModelViewSet
from .models import Movie
from .serializers import MovieSerializer
from .permissions import IsOwnerOrReadOnly

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class MovieViewSet(ModelViewSet):
    
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsOwnerOrReadOnly]

    filter_backends = [DjangoFilterBackend, SearchFilter]
    
    filterset_fields = ["genre", "release_year"]

    search_fields = ["title", "description"]    

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


