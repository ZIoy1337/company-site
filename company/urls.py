from django.urls import path

from . import views

urlpatterns = [
    path("catalog/", views.catalog, name="catalog"),
    path("news/", views.news_list, name="news"),
    # будь-яке зайве значення після news/
    path("news/<path:extra>", views.news_extra),
    path("management/", views.ManagementView.as_view(), name="management"),
]
