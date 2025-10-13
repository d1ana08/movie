from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (UserProfileViewSet, CountryViewSet, DirectorViewSet,
                    ActorViewSet, GenreViewSet, MovieViewSet, MovieLanguagesViewSet,
                    MomentsViewSet, RatingViewSet, FavoriteViewSet, FavoriteMovieViewSet ,HistoryViewSet)


router = DefaultRouter()
router.register(f'users',UserProfileViewSet, basename = 'users')
router.register(f'Country', CountryViewSet, basename = 'Countries')
router.register(f'Director', DirectorViewSet, basename = 'Directors')
router.register(f'Actor', ActorViewSet, basename = 'Actors')
router.register(f'Genre', GenreViewSet, basename = 'Genres')
router.register(f'Movie', MovieViewSet, basename = 'Movies')
router.register(f'Movie_Lan', MovieLanguagesViewSet, basename = 'Movie_Lan')
router.register(f'Moments', MomentsViewSet, basename = 'Moments')
router.register(f'Rating', RatingViewSet, basename = 'Rating')
router.register(f'Favorite', FavoriteViewSet, basename = 'Favorite')
router.register(f'Favorite_item', FavoriteViewSet, basename = 'Fav_item')
router.register(f'History', HistoryViewSet, basename = 'History')

urlpatterns = [
    path('', include(router.urls)),
]
