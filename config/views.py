from django.shortcuts import render
from django.urls import Resolver404


def page_not_found(request, exception):
    message = "Такої сторінки не існує."
    # Resolver404: маршрут не знайдено; інакше це наш raise Http404("...")
    if not isinstance(exception, Resolver404) and str(exception):
        message = str(exception)
    return render(request, "404.html", {"message": message}, status=404)
