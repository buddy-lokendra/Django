from django.db import models

# Create your models here.
from django.db import models

class Book(models.Model):
    bookname = models.CharField(max_length=100)
    bookprice = models.FloatField()
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.bookname
