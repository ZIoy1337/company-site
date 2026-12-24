from django.http import Http404
from django.shortcuts import render
from django.views import View

from .data import MANAGERS, NEWS


class Product:
    def __init__(self, name, price, discount, category, image):
        self.name = name
        self.price = price
        self.discount = discount
        self.category = category
        self.image = image  # шлях у папці static

    def final_price(self):
        return round(self.price * (100 - self.discount) / 100)


# FBV
def news_list(request):
    return render(request, "company/news.html", {"news": NEWS})


def news_extra(request, extra):
    raise Http404("Сторінку в розділі Новини не знайдено")


def catalog(request):
    products = [
        Product("Смартфон", 12999, 10, "Гаджети", "img/smartphone.svg"),
        Product("Навушники", 2499, 0, "Аксесуари", "img/headphones.svg"),
        Product("Механічна клавіатура", 3200, 15, "Периферія", "img/keyboard.svg"),
        Product("Монітор", 7800, 5, "Периферія", "img/monitor.svg"),
        Product("Павербанк", 1200, 0, "Аксесуари", "img/powerbank.svg"),
        Product("Бездротова миша", 899, 20, "Периферія", "img/mouse.svg"),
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
