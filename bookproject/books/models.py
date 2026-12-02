from django.db import models


class Book(models.Model):
    """A book record managed by the application."""

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=120)
    price = models.IntegerField(help_text="Price in rupees")

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.title} by {self.author}"
