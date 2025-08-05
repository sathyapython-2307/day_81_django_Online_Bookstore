
from django.shortcuts import render
from .models import Author, Category
from django.shortcuts import redirect


def home(request):
    authors = Author.objects.all()
    categories = Category.objects.all()
    return render(request, 'home.html', {'authors': authors, 'categories': categories})

def books_by_author(request, author_id):
    author = Author.objects.get(id=author_id)
    books = author.books.all()  # using related_name
    return render(request, 'books_by_author.html', {'author': author, 'books': books})

def books_by_category(request, category_id):
    category = Category.objects.get(id=category_id)
    books = category.books.all()  # reverse access using related_name
    return render(request, 'books_by_category.html', {'category': category, 'books': books})

def redirect_home(request):
    return redirect('/admin/')


