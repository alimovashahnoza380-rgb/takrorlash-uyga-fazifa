
# Create your models here.
from django.db import models

class Maxsulot(models.Model):
    title = models.CharField(max_length=150)
    price = models.IntegerField()
    info = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title