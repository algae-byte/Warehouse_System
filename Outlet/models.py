from django.db import models

# Create your models here.
class Outlet(models.Model):
    code = models.CharField(
        max_length=20, 
        unique=True,
        blank=True
    )
    name = models.CharField(
        max_length=50,
        null=False,
        blank=False,
    )
    address = models.CharField(
        max_length=50,
        blank=True
    )
    description = models.TextField(
        max_length=100,
        blank=True
    )

    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.name} - {self.address}'

