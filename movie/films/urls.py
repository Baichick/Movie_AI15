from .views import *
from django.urls import path


from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = (
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', CustomLoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),

    path('profile/', ProfileViewSet.as_view(), name='profile-list'),
    path('profile<int:pk>/', ProfileDetailViewSet.as_view(), name='profile_detail-list'),

    path('country/', CountryViewSet.as_view(), name='country-list'),
    path('director/', DirectorViewSet.as_view(), name='director-list'),
    path('director/<int:pk>/', DirectorDetailViewSet.as_view(), name='director_detail-list'),

    path('actor/', ActorViewSet.as_view(), name='actor-list'),
    path('actor/<int:pk>/', ActorDetailViewSet.as_view(), name='actor_detail-list'),

    path('genre/', GenreViewSet.as_view(), name='genre-list'),
    path('', MovieViewSet.as_view(), name='movie-list'),
    path('<int:pk>/', MovieDetailViewSet.as_view(), name='movie_detail-list'),

    path('movie-lan/', MovieLanguageViewSet.as_view(), name='movie-lan-list'),
    path('movie-lan/<int:pk>/', MovieLanguageDetailViewSet.as_view(), name='movie_detail-lan-list'),

    path('moments/', MomentsViewSet.as_view(), name='moments-list'),
    path('moments/<int:pk>/', MomentsDetailViewSet.as_view(), name='moments_detail-list'),

    path('rating/', RatingViewSet.as_view(), name='ratting-list'),
    path('rating/<int:pk>/', RatingDetailViewSet.as_view(), name='ratting_detail-list'),

    path('favorite/', FavoriteViewSet.as_view(), name='favorite-list'),
    path('favorite-movie/', FavoriteMovieViewSet.as_view(), name='favorite-movie-list'),
    path('favorite-movie/<int:pk>/', FavoriteMovieDetailViewSet.as_view(), name='favorite-movie_detail-list'),

    path('history/', HistoryViewSet.as_view(), name='history-list'),

)