from django.db import models

# Create your models here.

class Recipe(models.Model):
    title = models.CharField(max_length=300)
    content = models.TextField()
    author = models.CharField(max_length=100, default = "No Author")
    nrpages = models.IntegerField(max_length=100, default = 0)
    ingredients = models.TextField(max_length=500, default = "No Ingredients")

    def __str__(self):
        return self.title
