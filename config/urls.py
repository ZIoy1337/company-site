from django.urls import include, path

urlpatterns = [
    path("", include("main.urls")),
    path("", include("company.urls")),
]
