from rest_framework import serializers
from .models import Movie


class MovieSerializer(serializers.ModelSerializer):

    owner_username = serializers.CharField(
        source="owner.username",
        read_only=True
    )

    # poster_url = serializers.SerializerMethodField()
    average_rating = serializers.SerializerMethodField()
    review_count = serializers.SerializerMethodField()

    class Meta:
        model = Movie

        fields = [
            "id",
            "owner",
            "owner_username",
            "title",
            "description",
            "genre",
            "release_year",
            "poster",
            "average_rating",
            "review_count",
            # "poster_url",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "owner",
            "owner_username",
            "created_at",
            "updated_at",
        ]

    def validate_poster(self, value):

        if value:

            if value.size > 5 * 1024 * 1024:
                raise serializers.ValidationError(
                    "Image size cannot exceed 5MB."
                )

            allowed_extensions = ["jpg", "jpeg", "png", "webp"]

            extension = value.name.split(".")[-1].lower()

            if extension not in allowed_extensions:
                raise serializers.ValidationError(
                    "Only jpg, jpeg, png and webp files are allowed."
                )

        return value

    
    def get_average_rating(self, obj):

        reviews = obj.reviews.all()

        if not reviews.exists():
            return 0

        total = sum(review.rating for review in reviews)

        return round(total / reviews.count(), 1)


    def get_review_count(self, obj):
        return obj.reviews.count()