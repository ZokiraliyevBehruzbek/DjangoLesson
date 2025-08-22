from django.urls import path

from movies.views import MovieDetailView, MovieViewSet

urlpatterns = [
    path("list/", MovieViewSet.as_view({'get': 'list'}), name="movie-list"),
    path("detail/<int:id>/", MovieDetailView.as_view(), name="movie-detail"),
]
