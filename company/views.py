from django.http import Http404
from django.shortcuts import render
from django.views import View

from .data import MANAGERS, NEWS


# FBV
def news_list(request):
    return render(request, "company/news.html", {"news": NEWS})


def news_detail(request, news_id):
    for item in NEWS:
        if item["id"] == news_id:
            return render(request, "company/news_detail.html", {"item": item})
    raise Http404("Новину не знайдено")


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
