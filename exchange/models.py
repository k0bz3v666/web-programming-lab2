from django.db import models
from django.utils import timezone


class ExchangeProgram(models.Model):
    university = models.CharField(max_length=200)
    country = models.CharField(max_length=100, blank=True, default='')
    languages = models.CharField(max_length=200)
    places = models.PositiveIntegerField()
    deadline = models.DateField()
    description = models.TextField()

    class Meta:
        verbose_name = 'Програма обміну'
        verbose_name_plural = 'Програми обміну'

    def __str__(self):
        return self.university

    @property
    def is_open(self):
        return self.deadline >= timezone.localdate()
