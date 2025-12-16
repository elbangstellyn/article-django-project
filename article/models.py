from django.db import models
from django.urls import reverse

# Create your models here.
class Article(models.Model):
    title = models.CharField(max_length=150)
    authur = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    body = models.TextField(default='no content')

    def __str__(self):
        return self.title
    def get_absolute_url(self):
        return reverse("detail", args=[str(self.pk) ])
    
    
