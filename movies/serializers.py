from rest_framework import serializers
from .models import Movie

class MovieSerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(
        source="owner.username",
        read_only=True
    )
    class Meta:
        model = Movie
        fields = "__all__"
        read_only_fields = ["owner","owner_username", "created_at","updated_at"]