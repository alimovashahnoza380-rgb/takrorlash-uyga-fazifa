
from django.db import models

class Gurux(models.Model):
    nomi = models.CharField(max_length=100)
    oquvchilar_soni = models.IntegerField()

    def __str__(self):
        return self.nomi