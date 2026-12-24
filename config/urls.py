from django.contrib.staticfiles.views import serve
from django.urls import include, path, re_path

urlpatterns = [
    path("", include("main.urls")),
    path("", include("company.urls")),
    # при DEBUG = False Django не віддає CSS сам; лише для локального запуску
    re_path(r"^static/(?P<path>.*)$", serve, {"insecure": True}),
]

# глобальний обробник помилки 404
handler404 = "config.views.page_not_found"
