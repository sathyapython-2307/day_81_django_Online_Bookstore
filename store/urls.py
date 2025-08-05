
from django.urls import path
from . import views

urlpatterns = [
     path('', views.home, name='home'),
    path('author/<int:author_id>/', views.books_by_author, name='books_by_author'),
    path('category/<int:category_id>/', views.books_by_category, name='books_by_category'),
    
]
