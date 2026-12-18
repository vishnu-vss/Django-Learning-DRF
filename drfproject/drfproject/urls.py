from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("movies/", include("drfapp.urls")),
    # API Auth - For Test PurPose
    # path("APIs-auth/", include("rest_framework.urls")),

    # User APP URLs
    path("accounts/", include("user_app.APIs.urls")),
]
