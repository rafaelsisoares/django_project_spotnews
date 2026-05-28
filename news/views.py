from django.shortcuts import render
from .models import News


def index(request):
    context = News.objects.all()
    return render(request, "home.html", context)
