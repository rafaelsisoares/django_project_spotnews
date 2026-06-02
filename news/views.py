from django.shortcuts import render, get_object_or_404, redirect
from .models import News, Category
from .forms import CreateCategoryForm, CreateNewsForm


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


def create_category(request):
    form = CreateCategoryForm()

    if request.method == "POST":
        form = CreateCategoryForm(request.POST)

        if form.is_valid():
            Category.objects.create(**form.cleaned_data)
            return redirect("home-page")
    context = {"form": form}
    return render(request, "categories_form.html", context)


def create_news(request):
    form = CreateNewsForm()

    if request.method == "POST":
        form = CreateNewsForm(request.POST, request.FILES)
        print(request)

        if form.is_valid():
            form.save()
            return redirect("home-page")

    context = {"form": form}
    return render(request, "news_form.html", context)
