from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("movies/", include("drfapp.urls")),
    # API Auth - For Test PurPose
    # path("api-auth/", include("rest_framework.urls")),
]
