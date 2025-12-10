from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from multiselectfield import MultiSelectField



class Profile(AbstractUser):
    age = models.PositiveSmallIntegerField(default=0)
    phone_number = PhoneNumberField(region='KG', default='+996')
    STATUS_CHOICES = (
        ('simple', 'simple'),
        ('pro', 'pro')
    )
    status = models.CharField(max_length=15, choices=STATUS_CHOICES)

    def __str__(self):
        return self.username


class Country(models.Model):
    country_name = models.CharField(max_length=32)

    def __str__(self):
        return self.country_name


class Director(models.Model):
    director_name = models.CharField(max_length=32)
    bio = models.TextField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(null=True, blank=True)
    director_image = models.ImageField(upload_to='director_image')

    def __str__(self):
        return self.director_name

class Actor(models.Model):
    actor_name = models.CharField(max_length=32)
    bio = models.TextField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(null=True, blank=True)
    actor_image = models.ImageField(upload_to='actors_images')

    def __str__(self):
        return self.actor_name


class Genre(models.Model):
    genre_name = models.CharField(max_length=60)

    def __str__(self):
        return self.genre_name


class Movie(models.Model):
    movie_name = models.CharField(max_length=60)
    year = models.DateField()
    country = models.ManyToManyField(Country, related_name='movies')
    director = models.ManyToManyField(Director, related_name='director_movie')
    actor = models.ManyToManyField(Actor, related_name='actor_movies')
    genre = models.ManyToManyField(Genre, related_name='genre_movies')
    CHOICES_TYPE = (
        ('144', '144'),
        ('360', '360'),
        ('480', '480'),
        ('720', '720'),
        ('1080', '1080')
    )
    types = MultiSelectField(max_choices=5, choices=CHOICES_TYPE, default='720')
    movie_time = models.PositiveSmallIntegerField()
    description = models.TextField(null=True, blank=True)
    movie_trailer = models.FileField(upload_to='movie_trailers')
    movie_image = models.ImageField(upload_to='movie_images')
    STATUS_MOVIE = (
        ('simple', 'simple'),
        ('pro', 'pro')
    )
    status_movie = models.CharField(max_length=12, choices=STATUS_MOVIE, default='simple')

    def __str__(self):
        return self.movie_name


class MovieLanguages(models.Model):
    language = models.CharField(max_length=32)
    video = models.FileField(upload_to='languages_video')
    movie = models.ForeignKey(Movie, related_name='movie_language', on_delete=models.CASCADE)

    def __str__(self):
        return self.language

class Moments(models.Model):
    movie = models.ForeignKey(Movie, related_name='moments_movie', on_delete=models.CASCADE)
    movie_moments = models.FileField(upload_to='movie_moments')

    def __str__(self):
        return f'{self.movie.movie_name}'


class Rating(models.Model):
    user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, related_name='ratting_movie', on_delete=models.CASCADE)
    stars = [i for i in range(1,11)]
    text = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)


class Favorite(models.Model):
    user = models.OneToOneField(Profile, on_delete=models.CASCADE)


class FavoriteMovie(models.Model):
    favorite = models.ForeignKey(Favorite, related_name='favorite_movie', on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)




class History(models.Model):
    user = models.ForeignKey(Profile, related_name='history_user', on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    viewed_at = models.DateField(auto_now_add=True)