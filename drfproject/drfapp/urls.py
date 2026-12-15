from django.urls import path

# from drfapp.views import movie_list, movie_list_byid
from drfapp.views import MovieListAV, MovieListByidAV

urlpatterns = [
    # Class Based URLs
    path("list/", MovieListAV.as_view(), name="movie_list"),
    path("list/id=<int:pk>", MovieListByidAV.as_view(), name="movie_list_byid"),
    
    # Functionn Based URLs
    # path("list/", movie_list, name="movie_list"),
    # path("list/id=<int:pk>", movie_list_byid, name="movie_list_byid"),
]
