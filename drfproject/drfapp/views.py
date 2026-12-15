from rest_framework.response import Response
from rest_framework.decorators import api_view
from drfapp.models import Movie
from .serializers import MovieSerializer

# def movie_list(request):
#     movies = Movie.objects.all()
#     data = {
#         'movies': list(movies.values()),
#     }
#     return JsonResponse(data)


# Using Serializers - Class Based View
@api_view(["GET"])
def movie_list(request):
    movie = Movie.objects.all()
    serializer = MovieSerializer(movie, many=True)
    return Response(serializer.data)


# def movie_list_byid(request, pk):
#     movie = Movie.objects.get(pk=pk)
#     data = {
#         "name": movie.name,
#         "desc": movie.desc,
#         "isActive": movie.isActive,
#     }
#     return JsonResponse(data)


# Using Serializers - Class Based View
@api_view(["GET"])
def movie_list_byid(request, pk):
    movie = Movie.objects.get(pk=pk)
    serializer = MovieSerializer(movie)
    return Response(serializer.data)
