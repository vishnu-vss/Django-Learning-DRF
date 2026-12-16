from django.urls import include, path
from rest_framework.routers import DefaultRouter

from drfapp.views import (
    ReviewAPIView,
    ReviewCreateAPIView,
    ReviewListAPIView,
    StreamPlatformAPIView,
    StreamPlatformListAPIView,
    StreamPlatformViewSet,
    WatchListByidAPIView,
    WattchListAPIView,
)

router = DefaultRouter()
router.register("stream", StreamPlatformViewSet, basename="streamplatform")

urlpatterns = [
    path("list/", WattchListAPIView.as_view(), name="movie-list"),
    path("list/<int:pk>/", WatchListByidAPIView.as_view(), name="movie-details"),
    path("", include(router.urls)),
    path(
        "stream/<int:pk>/review-create/",
        ReviewCreateAPIView.as_view(),
        name="review-create",
    ),
    path(
        "stream/<int:pk>/review/",
        ReviewAPIView.as_view(),
        name="review-list",
    ),
    path(
        "stream/review/<int:pk>/",
        ReviewListAPIView.as_view(),
        name="review-detail",
    ),
]
