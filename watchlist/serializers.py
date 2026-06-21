from rest_framework import serializers

from .models import Watchlist


class WatchlistSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    movie_title = serializers.CharField(
        source="movie.title",
        read_only=True
    )

    class Meta:
        model = Watchlist
        fields = "__all__"
        read_only_fields = [
            "user",
            "username",
            "movie_title",
            "added_at",
        ]
    def validate(self, attrs):
        if self.instance:
            return attrs
        request = self.context["request"]
        movie = attrs["movie"]

        if Watchlist.objects.filter(
            user=request.user,
            movie=movie
        ).exists():
            raise serializers.ValidationError(
                "Movie already exists in watchlist."
            )
    

        return attrs