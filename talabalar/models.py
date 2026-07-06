from django.db import models

class Talaba(models.Model):
    ismi = models.CharField(max_length=100)
    yoshi = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.ismi
# Create your models here.
