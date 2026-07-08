from django.db import models

# Create your models here.


class Book(models.Model):

    GENRE_CHOICES = [
        ("roman", "Roman"),
        ("fantastika", "Fantastika"),
        ("detektiv", "Detektiv"),
        ("ilmiy", "Ilmiy"),
        ("sarguzasht", "Sarguzasht"),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    published_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    genre = models.CharField(choices=GENRE_CHOICES, default = 'roman')

    class Meta:
        verbose_name = "Book"
        verbose_name_plural = "Books"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


