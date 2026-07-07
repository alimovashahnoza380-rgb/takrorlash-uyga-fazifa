from django.db import models

# Create your models here.


class Telefon(models.Model):
    nomi = models.CharField(max_length=100)
    narxi = models.IntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nomi}"