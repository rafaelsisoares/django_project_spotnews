from django.shortcuts import render
from .models import News


def index(request):
    context = News.objects.all()
    for item in context:
        item.created_at = item.created_at.strftime("%d/%m/%Y")
    return render(request, "home.html", {"news": context})


def news_details(request, id):
    news = News.objects.get(id)
    news.created_at = news.created_at.strftime("%d/%m/%Y")
    context = {"news": news}
    return render(request, "news_details.html", context)
