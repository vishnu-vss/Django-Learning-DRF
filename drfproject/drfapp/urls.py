from django.urls import path


from drfapp.views import (
    StreamPlatformListAPIView,
    WatchListByidAPIView,
    WattchListAPIView,
    StreamPlatformAPIView,
    ReviewAPIView,
    ReviewListAPIView,
    ReviewCreateAPIView,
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
    path(
        "stream/id=<int:pk>/review-create/",
        ReviewCreateAPIView.as_view(),
        name="review-create",
    ),
    path(
        "stream/id=<int:pk>/review/",
        ReviewAPIView.as_view(),
        name="review-list",
    ),
    path(
        "stream/review/id=<int:pk>",
        ReviewListAPIView.as_view(),
        name="review-detail",
    ),
]
