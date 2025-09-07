from django.db import models

# Create your models here.
class Quote(models.Model):
    text = models.TextField(unique=True, blank=False, null=False)
    source = models.CharField(max_length=200, blank=False, null= False)
    weight = models.PositiveIntegerField(default=1)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)
    views = models.PositiveIntegerField(default=0)

    def __str__(self):
        text = self.text if self.text else "Без текста"
        source = self.source if self.source else "Неизвестный источник"
        return f"{text[:50]}... ({source})"