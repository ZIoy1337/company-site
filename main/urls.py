from django.urls import path
from django.views.generic import TemplateView

pages = {
    "home": "",
    "news": "news/",
    "management": "management/",
    "about": "about/",
    "contacts": "contacts/",
}

urlpatterns = [
    path(url, TemplateView.as_view(template_name=f"main/{name}.html"), name=name)
    for name, url in pages.items()
]
