from django.urls import path
from .import views


urlpatterns = [
	path('',views.index, name='index'),
	path('register/', views.register, name='register'),
	path('login/', views.login, name='login'),
	path('logout/', views.logout, name='logout'),
	path('books/', views.books, name='books'),
	path('books/add/', views.add_book, name='add_book'),
	path('books/<int:book_id>/', views.book_detail, name='book_detail'),
	path('books/<int:book_id>/favorite/', views.favorite, name='favorite'),
	path('books/<int:book_id>/unfavorite/', views.unfavorite, name='unfavorite'),
	path('books/<int:book_id>/edit/', views.edit_book, name='edit_book'),
	path('books/<int:book_id>/delete/', views.delete_book, name='delete_book'),
	path('my-favorites/', views.my_favorites, name='my_favorites'),
]