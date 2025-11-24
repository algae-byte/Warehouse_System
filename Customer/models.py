from django.db import models

# Create your models here.
class Customer(models.Model):
    full_name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    email = models.EmailField(unique=True)
    contact_number = models.CharField(max_length=20, unique=True)

    is_deleted = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.full_name} - {self.email}'

