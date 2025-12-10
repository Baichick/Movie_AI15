from rest_framework import serializers
from  .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = Profile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class ProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'username', 'phone_number', 'status']


class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']

class DirectorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name', 'bio', 'age', 'director_image']

class ActorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name', 'bio', 'age', 'actor_image']

class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']


class MovieListSerializers(serializers.ModelSerializer):
    country = CountrySerializers(read_only=True, many=True)
    genre = GenreSerializers(read_only=True, many=True)

    class Meta:
        model = Movie
        fields = ['id', 'movie_image', 'movie_name', 'year', 'country',
                  'genre', 'status_movie']



class MovieLanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['language', 'video']



class MomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie_moments']

class RatingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ['user', 'stars', 'text', 'created_date']


class FavoriteMovieSerializers(serializers.ModelSerializer):
    user = ProfileSerializers(read_only=True, many=True)

    class Meta:
        model = FavoriteMovie
        fields = ['favorite', 'movie', 'user']

class FavoriteSerializers(serializers.ModelSerializer):
    favorite_movie = FavoriteMovieSerializers(read_only=True, many=True)

    class Meta:
        model = Favorite
        fields = ['user', 'favorite_movie']



class HistorySerializers(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = ['user', 'movie', 'viewed_at']


class MovieDetailSerializers(serializers.ModelSerializer):
    country = CountrySerializers(read_only=True, many=True)
    director = DirectorSerializers(read_only=True, many=True)
    actor = ActorSerializers(read_only=True, many=True)
    genre = GenreSerializers(read_only=True, many=True)
    movie_language = MovieLanguageSerializers(read_only=True, many=True)
    moments_movie = MomentsSerializers(read_only=True, many=True)
    ratting_movie = RatingSerializers(read_only=True, many=True)

    class Meta:
        model = Movie
        fields = ['movie_name', 'movie_image', 'year', 'country', 'director', 'actor',
                  'genre', 'types', 'movie_time', 'description',
                  'movie_trailer', 'status_movie', 'movie_language', 'moments_movie',
                  'ratting_movie']