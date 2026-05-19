from django.db import models

# Create your models here.
class Nazwa(models.Model):
    Nazwa_wensza = models.TextField(max_length=100)
