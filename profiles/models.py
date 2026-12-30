from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Profile(models.Model):
    name = models.CharField("What's your name?", max_length=80)
    age = models.PositiveIntegerField("What's your age?",
                                      validators=[MinValueValidator(1), MaxValueValidator(120)])
    ambition = models.CharField("What's your ambition?", max_length=120)
    city = models.CharField("Where are you from?", max_length=80, blank=True)
    hobby = models.CharField("What do you enjoy doing?", max_length=80, blank=True)
    photo = models.ImageField("Upload your photo", upload_to='photos/')
