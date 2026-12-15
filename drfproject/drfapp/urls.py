from django.urls import path
from drfapp.views import movie_list, movie_list_byid

urlpatterns = [
    path("list/", movie_list, name="movie_list"),
    path("list/id=<int:pk>", movie_list_byid, name="movie_list_byid"),
]
