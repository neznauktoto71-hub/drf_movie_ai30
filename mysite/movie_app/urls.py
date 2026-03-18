from django.urls import path, include
from .views import (UserProfileViewSet, CountryViewSet, ActorViewSet, DirectoryViewSet,
                    MovieDetailViewSet, MovieListViewSet, MovieMomentsViewSet, MovieLanguageViewSet, ReviewViewSet,
                    FavoriteViewSet, GenreViewSet, CustomLoginView, RegisterView, LogoutView)

from rest_framework import routers


router = routers.DefaultRouter()

router.register(r'userprofile', UserProfileViewSet, basename='user-profile')
router.register(r'country', CountryViewSet, basename='country')
router.register(r'actor', ActorViewSet, basename='actor')
router.register(r'directory', DirectoryViewSet, basename='directory')
router.register(r'moviemoments', MovieMomentsViewSet, basename='movie-moments')
router.register(r'movielanguage', MovieLanguageViewSet, basename='movie-language')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'favorite', FavoriteViewSet, basename='favorite')
router.register(r'genre', GenreViewSet, basename='genre')

urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('movie/', MovieListViewSet.as_view(), name='movie-list'),
    path('movie/<int:pk>/', MovieDetailViewSet.as_view(), name='movie-detail')
]