from django.shortcuts import render
from django.views import View

SERVICES = [
    ("Відділення", "Відправлення та отримання посилок поруч із домом."),
    ("Поштомати", "Самостійне отримання посилки у зручний час."),
    ("Кур’єрська доставка", "Забираємо та привозимо за вашою адресою."),
    ("Міжнародна доставка", "Відправлення за кордон під брендом Nova Post."),
    ("NovaPay", "Фінансові послуги групи: перекази та оплата."),
    ("Для бізнесу", "Доставка замовлень інтернет-магазинів і вантажів."),
]


# FBV: функції-представлення
def home(request):
    return render(request, "main/home.html", {"services": SERVICES})


def about(request):
    return render(request, "main/about.html")


# CBV з методом get
class ContactsView(View):
    def get(self, request):
        return render(request, "main/contacts.html")
