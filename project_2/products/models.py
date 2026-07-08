from django.db import models

# Create your models here.
class Product(models.Model):
    model = models.CharField(max_length = 50)
    brand = models.CharField(max_length = 50)
    color = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    mileage = models.PositiveIntegerField(help_text="Kilometrda")
    transmission = models.CharField(max_length=20)
    desc = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        verbose_name = 'Car'
        verbose_name_plural = 'Cars'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.model} {self.brand}'
