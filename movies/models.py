from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Movie(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    thumbnail = models.ImageField(upload_to='thumbnails/')

    video = models.FileField(upload_to='videos/')

    category = models.ForeignKey(Category,
                                 on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ContinueWatching(models.Model):

    user = models.ForeignKey(User,
                             on_delete=models.CASCADE)

    movie = models.ForeignKey(Movie,
                              on_delete=models.CASCADE)

    watched_time = models.IntegerField(default=0)