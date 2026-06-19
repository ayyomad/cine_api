from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = Review
        fields = "__all__"
        read_only_fields = [
            "user",
            "username",
            "created_at",
        ]

    def validate(self, attrs):
        request = self.context["request"]
        movie = attrs["movie"]

        if self.instance:
            return attrs

        if Review.objects.filter(
            user=request.user,
            movie=movie
        ).exists():
            raise serializers.ValidationError(
                "You have already reviewed this movie."
            )

        return attrs

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Rating must be between 1 and 5."
            )

        return value