from django.db import models

# Create your models here.
class Quote(models.Model):
    text = models.TextField(unique=True)
    source = models.CharField(max_length=200)
    weight = models.PositiveIntegerField(default=1)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)
    views = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.text}...({self.source})"