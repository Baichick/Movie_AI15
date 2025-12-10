from .models import Movie
from django_filters import FilterSet


class MovieFilter(FilterSet):
    class Meta:
        model = Movie
        fields = {
            'movie_name': ['exact'],
            'status_movie': ['exact'],
            'year': ['exact']
        }
