from django import forms
from .models import News
from datetime import date


class CreateCategoryForm(forms.Form):
    name = forms.CharField(
        max_length=200,
        label="Nome"
    )


class CreateNewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = "__all__"
        labels = {
            "title": "Título",
            "content": "Conteúdo",
            "author": "Autoria",
            "created_at": "Criado em",
            "image": "URL da Imagem",
            "categories": "Categorias"
        }
        widgets = {
            "created_at": forms.DateInput(
                {"type": "date", "value": date.today()}
            ),
            "categories": forms.CheckboxSelectMultiple(
                {"name": "categories"}
            )
        }
