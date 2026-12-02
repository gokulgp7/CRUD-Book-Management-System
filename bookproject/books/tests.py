from django.test import TestCase
from django.urls import reverse

from .models import Book


class BookCrudTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(
            title="The Alchemist", author="Paulo Coelho", price=350
        )

    def test_list_view_shows_books(self):
        response = self.client.get(reverse("books:book_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The Alchemist")
        self.assertContains(response, "Paulo Coelho")

    def test_create_book(self):
        response = self.client.post(
            reverse("books:book_create"),
            {"title": "Clean Code", "author": "Robert C. Martin", "price": 499},
            follow=True,
        )
        self.assertRedirects(response, reverse("books:book_list"))
        self.assertTrue(Book.objects.filter(title="Clean Code").exists())
        self.assertContains(response, "was added successfully")

    def test_create_rejects_invalid_data(self):
        response = self.client.post(
            reverse("books:book_create"), {"title": "", "author": "", "price": ""}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 1)

    def test_update_book_price(self):
        response = self.client.post(
            reverse("books:book_update", args=[self.book.pk]),
            {"title": self.book.title, "author": self.book.author, "price": 275},
            follow=True,
        )
        self.assertRedirects(response, reverse("books:book_list"))
        self.book.refresh_from_db()
        self.assertEqual(self.book.price, 275)
        self.assertContains(response, "was updated successfully")

    def test_delete_book(self):
        response = self.client.post(
            reverse("books:book_delete", args=[self.book.pk]), follow=True
        )
        self.assertRedirects(response, reverse("books:book_list"))
        self.assertFalse(Book.objects.filter(pk=self.book.pk).exists())
        self.assertContains(response, "was deleted successfully")

    def test_delete_requires_confirmation_page_first(self):
        response = self.client.get(reverse("books:book_delete", args=[self.book.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Book.objects.filter(pk=self.book.pk).exists())
