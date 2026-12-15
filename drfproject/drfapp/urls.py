from django.urls import path


from drfapp.views import (
    StreamPlatformListAPIView,
    WatchListByidAPIView,
    WattchListAPIView,
    StreamPlatformAPIView,
)

urlpatterns = [
    path("list/", WattchListAPIView.as_view(), name="movie_list"),
    path("list/id=<int:pk>", WatchListByidAPIView.as_view(), name="movie_list_byid"),
    # StreamPlatform
    path("stream/", StreamPlatformAPIView.as_view(), name="stream"),
    path(
        "stream/id=<int:pk>", StreamPlatformListAPIView.as_view(), name="stream_by_id"
    ),
]
