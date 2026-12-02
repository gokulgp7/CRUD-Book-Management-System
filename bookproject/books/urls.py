from django.urls import path

from . import views

app_name = "books"

urlpatterns = [
    path("", views.book_list, name="book_list"),
    path("add/", views.book_create, name="book_create"),
    path("update/<int:pk>/", views.book_update, name="book_update"),
    path("delete/<int:pk>/", views.book_delete, name="book_delete"),
]
