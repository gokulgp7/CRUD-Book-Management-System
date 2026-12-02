from django import forms

from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "price"]
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "e.g. The Alchemist", "autofocus": True}
            ),
            "author": forms.TextInput(attrs={"placeholder": "e.g. Paulo Coelho"}),
            "price": forms.NumberInput(attrs={"placeholder": "e.g. 350", "min": 0}),
        }

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price < 0:
            raise forms.ValidationError("Price cannot be negative.")
        return price
