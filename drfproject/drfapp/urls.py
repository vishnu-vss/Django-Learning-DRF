from django.urls import path


from drfapp.views import (
    StreamPlatformListAPIView,
    WatchListByidAPIView,
    WattchListAPIView,
    StreamPlatformAPIView,
)

urlpatterns = [
    path("list/", WattchListAPIView.as_view(), name="movie-list"),
    path("list/id=<int:pk>", WatchListByidAPIView.as_view(), name="movie-details"),
    # StreamPlatform
    path("stream/", StreamPlatformAPIView.as_view(), name="stream"),
    path(
        "stream/id=<int:pk>",
        StreamPlatformListAPIView.as_view(),
        name="streamplatform-detail",
    ),
]
