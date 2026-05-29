from django.shortcuts import render, get_object_or_404
from .models import News


def index(request):
    context = News.objects.all()
    for item in context:
        item.created_at = item.created_at.strftime("%d/%m/%Y")
    return render(request, "home.html", {"news": context})


def news_details(request, news_id):
    news = get_object_or_404(News, id=news_id)
    news.created_at = news.created_at.strftime("%d/%m/%Y")
    context = {"news": news}
    return render(request, "news_details.html", context)
