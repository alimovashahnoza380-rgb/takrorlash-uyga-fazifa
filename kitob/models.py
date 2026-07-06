from django.db import models

class Kitob(models.Model):
    nomi = models.CharField(max_length=150)
    varoqlar_soni = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nomi