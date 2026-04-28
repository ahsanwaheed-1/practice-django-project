from django.db import models
from django.core.exceptions import ValidationError

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()

    class Meta:
        constraints = [
            models.CheckConstraint(name='price_positive', check=models.Q(price__gt=0)),
        ]
        
    def clean(self):
        if(self.price < 0): 
            raise ValidationError("Price cannot be negative")

    def __str__(self):
        return self.name
