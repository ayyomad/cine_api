from rest_framework.viewsets import ModelViewSet

from .models import Watchlist
from .serializers import WatchlistSerializer


class WatchlistViewSet(ModelViewSet):
    serializer_class = WatchlistSerializer

    def get_queryset(self):
        return Watchlist.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user
        )