from django.db import models

# Create your models here.
class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.name}'