from django.shortcuts import render, get_object_or_404
from django.db.models import Avg
from .models import Book

def book_list(request):
    books = Book.objects.select_related('publisher').prefetch_related('stores', 'reviews').annotate(
        avg_rating=Avg('reviews__rating')
    ).all()
    return render(request, 'books/book_list.html', {'books': books})

def book_detail(request, pk):
    book = get_object_or_404(
        Book.objects.select_related('publisher').prefetch_related('stores', 'reviews'),
        pk=pk
    )
    return render(request, 'books/book_detail.html', {'book': book})
