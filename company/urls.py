from django.urls import path

from . import views

urlpatterns = [
    path("news/", views.news_list, name="news"),
    path("news/<int:news_id>/", views.news_detail, name="news_detail"),
    path("management/", views.ManagementView.as_view(), name="management"),
]
