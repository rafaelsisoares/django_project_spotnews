from django.core.exceptions import ValidationError


def validate_news_title(title):
    if len(title.split(" ")) <= 1:
        raise ValidationError(
            "O título deve conter pelo menos 2 palavras."
        )


def validate_content(value: str):
    if len(value) == 0:
        raise ValidationError("Este campo não pode estar vazio.")
