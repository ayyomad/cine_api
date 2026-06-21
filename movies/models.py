from django.db import models
from django.conf import settings


class Movie(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="movies"
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    genre = models.CharField(max_length=150)
    release_year = models.IntegerField()

    poster = models.ImageField(
    upload_to="posters/%Y/%m/",
    blank=True,
    null=True
)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

