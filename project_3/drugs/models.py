from django.db import models



class Drug(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    expiry_date = models.DateField()
    desc= models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Drug"
        verbose_name_plural = "Drugs"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name