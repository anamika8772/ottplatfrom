from django.shortcuts import render
from django.shortcuts import get_object_or_404

from .models import Movie
from django.contrib.auth.decorators import login_required



def home(request):

    movies = Movie.objects.all()

    trending = Movie.objects.all()[:5]

    return render(request,
                  'home.html',
                  {
                      'movies': movies,
                      'trending': trending
                  })



def movie_detail(request, id):

    movie = get_object_or_404(Movie, id=id)

    return render(request,
                  'movie_detail.html',
                  {
                      'movie': movie
                  })