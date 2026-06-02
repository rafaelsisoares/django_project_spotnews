from django.db import models
from .validators import validate_news_title, validate_content


class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class User(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(max_length=200)
    password = models.CharField(max_length=200)
    role = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(
        max_length=200,
        validators=[validate_content, validate_news_title]
    )
    content = models.TextField(validators=[validate_content], default="")
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="news"
    )
    created_at = models.DateField()
    image = models.ImageField(upload_to="img/", blank=True)
    categories = models.ManyToManyField(Category, related_name="news")

    def add_category(self, category):
        self.categories.set(category)
        self.save()

    def remove_category(self, category):
        self.categories.remove(category)
        self.save()

    def __str__(self):
        return self.title
