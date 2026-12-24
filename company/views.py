from django.http import Http404
from django.shortcuts import render
from django.views import View

from .data import MANAGERS, NEWS


# FBV
def news_list(request):
    return render(request, "company/news.html", {"news": NEWS})


def news_extra(request, extra):
    raise Http404("Сторінку в розділі Новини не знайдено")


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
