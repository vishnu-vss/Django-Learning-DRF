from django.db import DatabaseError
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from drfapp.models import Movie
from .serializers import MovieSerializer


# Using Serializers - Function Based View
@api_view(["GET", "POST"])
def movie_list(request):
    if request.method == "GET":
        try:
            movies = Movie.objects.all()
            serializer = MovieSerializer(movies, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except DatabaseError as exc:
            return Response(
                {"error": "Failed to fetch movies", "detail": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    if request.method == "POST":
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except DatabaseError as exc:
                return Response(
                    {"error": "Failed to create movie", "detail": str(exc)},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Using Serializers - Function Based View
@api_view(["GET", "PUT", "DELETE"])
def movie_list_byid(request, pk):
    try:
        movie = Movie.objects.get(pk=pk)
    except Movie.DoesNotExist:
        return Response(
            {"error": "Movie not found"},
            status=status.HTTP_404_NOT_FOUND,
        )
    except DatabaseError as exc:
        return Response(
            {"error": "Database error occurred", "detail": str(exc)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    # GET Data
    if request.method == "GET":
        serializer = MovieSerializer(movie)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # UPDATE Data
    if request.method == "PUT":
        serializer = MovieSerializer(movie, data=request.data)
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            except DatabaseError as exc:
                return Response(
                    {"error": "Failed to update movie", "detail": str(exc)},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE Data
    if request.method == "DELETE":
        try:
            movie.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except DatabaseError as exc:
            return Response(
                {"error": "Failed to delete movie", "detail": str(exc)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
