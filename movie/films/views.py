from rest_framework import viewsets, generics, permissions, status
from rest_framework.filters import SearchFilter
from .filters import MovieFilter
from .serializers import *
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class ProfileViewSet(generics.ListCreateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializers


class ProfileDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializers


class CountryViewSet(generics.ListCreateAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySerializers


class DirectorViewSet(generics.ListCreateAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializers


class DirectorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializers


class ActorViewSet(generics.ListCreateAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializers


class ActorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializers


class GenreViewSet(generics.ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializers


class MovieViewSet(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_class = MovieFilter
    search_fields = ['movie_name']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MovieDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializers
    permission_classes = [permissions.IsAuthenticated]


class MovieLanguageViewSet(generics.ListCreateAPIView):
    queryset = MovieLanguages.objects.all()
    serializer_class = MovieLanguageSerializers


class MovieLanguageDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = MovieLanguages.objects.all()
    serializer_class = MovieLanguageSerializers

class MomentsViewSet(generics.GenericAPIView):
    queryset = Moments.objects.all()
    serializer_class = MomentsSerializers

class MomentsDetailViewSet(generics.GenericAPIView):
    queryset = Moments.objects.all()
    serializer_class = MomentsSerializers

class RatingViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializers

class RatingDetailViewSet(generics.ListCreateAPIView):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializers

class FavoriteViewSet(generics.ListAPIView):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers


class FavoriteMovieViewSet(generics.ListCreateAPIView):
    queryset = FavoriteMovie.objects.all()
    serializer_class = FavoriteMovieSerializers


class FavoriteMovieDetailViewSet(generics.RetrieveDestroyAPIView):
    queryset = FavoriteMovie.objects.all()
    serializer_class = FavoriteMovieSerializers


class HistoryViewSet(generics.ListAPIView):
    queryset = History.objects.all()
    serializer_class = HistorySerializers

class HistoryDetailViewSet(generics.RetrieveDestroyAPIView ):
    queryset = History.objects.all()
    serializer_class = HistorySerializers