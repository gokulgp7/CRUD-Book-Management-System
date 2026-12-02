from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm
from .models import Book


def book_list(request):
    """READ: show every book stored in the database."""
    books = Book.objects.all()
    return render(request, "books/book_list.html", {"books": books})


def book_create(request):
    """CREATE: add a new book using a ModelForm."""
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save()
            messages.success(request, f'"{book.title}" was added successfully.')
            return redirect("books:book_list")
    else:
        form = BookForm()

    return render(
        request,
        "books/book_form.html",
        {"form": form, "page_title": "Add Book", "button_label": "Save Book"},
    )


def book_update(request, pk):
    """UPDATE: modify an existing book, including its price."""
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            book = form.save()
            messages.success(request, f'"{book.title}" was updated successfully.')
            return redirect("books:book_list")
    else:
        form = BookForm(instance=book)

    return render(
        request,
        "books/book_form.html",
        {
            "form": form,
            "book": book,
            "page_title": "Update Book",
            "button_label": "Update Book",
        },
    )


def book_delete(request, pk):
    """DELETE: remove a book after the user confirms."""
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        title = book.title
        book.delete()
        messages.success(request, f'"{title}" was deleted successfully.')
        return redirect("books:book_list")

    return render(request, "books/book_confirm_delete.html", {"book": book})
