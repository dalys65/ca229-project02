from django.db import models
from pages.models import Character
from django.urls import reverse


class SpinOff(models.Model):
    char = models.ForeignKey(Character, on_delete=models.CASCADE)
    explanation = models.TextField(max_length=250)
    name = models.TextField(max_length=60)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('SpinOffList')