from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User, Book
import bcrypt

#Login/Register:

def index(request):
	if 'user_ID' in request.session:
		return redirect('/books')
	return render(request, 'index.html')

def register(request):
	if request.method != 'POST':
		return redirect ('/')
	errors = User.objects.register_validator(request.POST)
	if errors:
		for val in errors.values():
			messages.error(request, val)
		return redirect('/')

	pw_hash = bcrypt.hashpw(
		request.POST['password'].encode(),
		bcrypt.gensalt()
	).decode()

	user = User.objects.create(
		first_name = request.POST['first_name'],
		last_name = request.POST['last_name'],
		email = request.POST['email'],
		password = pw_hash,
	)
	request.session['user_id'] = user.id
	return redirect('/books')


def login(request):
	if request.method != 'POST':
		return redirect('/')
	errors = User.objects.login_validator(request.POST)
	if errors:
		for val in errors.values():
			messages.error(request, val)
		return redirect('/')
	user = User.objects.get(email=request.POST['email'])
	request.session['user_id'] = user.id
	return redirect('/books')



def logout(request):
	request.session.flush()
	return redirect('/')



def books(request):
	if 'user_id' not in request.session:
		return redirect('/')
	context = {
		'user': User.objects.get(id=request.session['user_id']),
		'all_books': Book.objects.all().order_by('-created_at')
	}
	return render(request, 'books.html', context)


def add_book(request):
	if request.method != 'POST':
		return redirect('/books')
	if 'user_id' not in request.session:
		return redirect('/')
	errors = Book.objects.book_validator(request.POST)
	if errors:
		for val in errors.values():
			messages.error(request, val)
		return redirect('/books')
	user = User.objects.get(id=request.session['user_id'])
	book = Book.objects.create(
		title = request.POST['title'],
		desc = request.POST['desc'],
		uploaded_by = user
	)

	book.users_who_like.add(user)
	return redirect('/books')

def book_detail(request, book_id):
	if 'user_id' not in request.session:
		return redirect('/')
	user = User.objects.get(id=request.session['user_id'])
	book = Book.objects.get(id=book_id)
	context = {
		'user': user,
		'book': book,
		'already_liked': book.users_who_like.filter(id=user.id).exists()
	}
	return render(request, 'book_detail.html', context)


def favorite(request, book_id):
	if 'user_id' not in request.session:
		return redirect('/')
	user = User.objects.get(id=request.session['user_id'])
	book = Book.objects.get(id=book_id)
	book.users_who_like.add(user)
	return redirect(f'/books/{book_id}')


def unfavorite(request, book_id):
	if 'user_id' not in request.session:
		return redirect('/')
	user = User.objects.get(id=request.session['user_id'])
	book = Book.objects.get(id=book_id)
	book.users_who_like.remove(user)
	return redirect(f'/books/{book_id}')


#============edit and delete books--------------

def edit_book(request, book_id):
	if 'user_id' not in request.session:
		return redirect('/')
	book = Book.objects.get(id=book_id)
	# only who uploaded the book can edit the book
	if book.uploaded_by.id != request.session['user_id']:
		return redirect('/books')
	if request.method == 'GET':
		context = {
			'book': book,
			'user': User.objects.get(id=request.session['user_id'])
		}
		return render(request, 'edit_book.html', context)
	
	#POST/ save the changes
	errors = Book.objects.book_validator(request.POST)
	if errors:
		for val in errors.values():
			messages.error(request, val)
		return redirect(f'/books/{book.id}/edit')
	book.title = request.POST['title']
	book.desc = request.POST['desc']
	book.save()
	return redirect(f'/books/{book_id}')

def delete_book(request, book_id):
	if 'user_id' not in request.session:
		return redirect('/')
	book = Book.objects.get(id=book_id)
	if book.uploaded_by.id == request.session['user_id']:
		book.delete()
	return redirect('/books')


def my_favorites(request):
	if 'user_id' not in request.session:
		return redirect('/')
	context = {
		'user': User.objects.get(id=request.session['user_id'])
	}
	return render(request, 'my_favorites.html', context)