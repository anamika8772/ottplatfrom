from django.db import models
from django.contrib.auth.models import User

from movies.models import Movie


class Review(models.Model):

    user = models.ForeignKey(User,
                             on_delete=models.CASCADE)

    movie = models.ForeignKey(Movie,
                              on_delete=models.CASCADE)

    rating = models.IntegerField()

    comment = models.TextField()