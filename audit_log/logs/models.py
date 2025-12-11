from django.db import models
from auditlog.registry import auditlog

# Create your models here.

class Item(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()

    def __str__(self):
        return self.name

auditlog.register(Item)

