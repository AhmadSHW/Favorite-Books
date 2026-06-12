from django.db import models
import re
import bcrypt


class UserManager(models.Manager):
	def register_validator(self, postData):
		errors = {}
		
		if len(postData['first_name']) < 2:
			errors['first_name'] = "First name must be at least 2 characters"

		if len(postData['last_name']) < 2:
			errors['last_name'] = "last name must be at least 2 characters"

		EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9/_-]+\.[a-zA-Z]+$')
		if not EMAIL_REGEX.match(postData['email']):
			errors['email'] = 'the wrong email'
		
		if User.objects.filter(email=postData['email']).exists():
			errors['email_taken'] = "email already exists"

		if len(postData['password']) < 8:
			errors['password'] = 'the password must be at least 8 characters'

		if postData['password'] != postData['confirm_pw']:
			errors['confirm_pw'] = 'Inavlid Password'

		return errors
	
	def login_validator(self, postData):
		errors = {}
		user = User.objects.filter(email=postData['email'])
		if not user:
			errors['login'] = "invalid email or password"
		else:
			if not bcrypt.checkpw(
				postData['password'].encode(),
				user[0].password.encode()
			):
				errors['login'] = "invalid email or password"
		return errors
	

class User(models.Model):
	first_name = models.CharField(max_length=255)
	last_name = models.CharField(max_length=255)
	email = models.EmailField(max_length=255, unique=True)
	password = models.CharField(max_length=255)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	objects = UserManager()


	def __str__(self):
		return f"{self.first_name} {self.last_name}"
	
#=====================BookManager -- validator for the Book------------------
class BookManager(models.Manager):
	def book_validator(self, postData):
		errors = {}

		if len(postData['title']) < 2:
			errors['title'] = 'Title must be at least 2 characters'

		if len(postData['desc']) < 5:
			errors['desc'] = "description must be at least 5 characters"

		return errors
	

class Book(models.Model):
	title = models.CharField(max_length=255)
	desc = models.TextField()

	uploaded_by = models.ForeignKey(
		User, 
		related_name="books_uploaded",
		on_delete=models.CASCADE
	)

	users_who_like = models.ManyToManyField(
		User,
		related_name='liked_books'
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	objects = BookManager()

	def __str__(self):
		return self.title