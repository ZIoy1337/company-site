from django.http import Http404
from django.shortcuts import render
from django.views import View

from .data import MANAGERS, NEWS
from .products import Product


# FBV
def news_list(request):
    return render(request, "company/news.html", {"news": NEWS})


def news_extra(request, extra):
    raise Http404("Сторінку в розділі Новини не знайдено")


def catalog(request):
    products = [
        Product("Смартфон", 12999, 10, "Гаджети"),
        Product("Навушники", 2499, 0, "Аксесуари"),
        Product("Механічна клавіатура", 3200, 15, "Периферія"),
        Product("Монітор", 7800, 5, "Периферія"),
        Product("Павербанк", 1200, 0, "Аксесуари"),
    ]
    return render(request, "company/catalog.html", {"products": products})


# CBV з методами dispatch і get
class ManagementView(View):
    template_name = "company/management.html"

    def dispatch(self, request, *args, **kwargs):
        # виконується перед get/post: додаємо власний заголовок відповіді
        response = super().dispatch(request, *args, **kwargs)
        response["X-Page"] = "management"
        return response

    def get(self, request):
        return render(request, self.template_name, {"managers": MANAGERS})
