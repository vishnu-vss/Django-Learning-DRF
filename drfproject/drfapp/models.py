from django.db import models


class Movie(models.Model):
    name = models.CharField(max_length=50)
    desc = models.CharField(max_length=100)
    isActive = models.BooleanField(default=True)

    def __str__(self):
        return self.name
