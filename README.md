# 📚 Favorite Books

A full-stack Django web application where users can upload their favorite books and favorite books uploaded by others.

---

## 🚀 Features

- User Registration & Login with validation and bcrypt password hashing
- Add books with title and description
- Books added automatically get favorited by the uploader
- View all books on the main page with favorite counts
- Click any book to see its detail page
- Favorite / Un-Favorite books
- Edit or Delete your own books
- View a personal list of all your favorited books (Sensei Bonus)
- Ninja Bonus: Main page shows "Already Favorited" if you've favorited a book

---

## 🛠️ Tech Stack

- **Backend:** Python, Django 6.x
- **Frontend:** HTML, Bootstrap 5
- **Database:** SQLite
- **Security:** bcrypt password hashing

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/favorite-books.git
cd favorite-books
```

### 2. Create and activate a virtual environment
```bash
python -m venv django_env
# Windows
django_env\Scripts\activate
# Mac/Linux
source django_env/bin/activate
```

### 3. Install dependencies
```bash
pip install django bcrypt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Start the server
```bash
python manage.py runserver
```

### 6. Open in browser
```
http://localhost:8000/
```

---

## 🗄️ Database Models

### User
| Field | Type |
|---|---|
| first_name | CharField |
| last_name | CharField |
| email | EmailField (unique) |
| password | CharField (bcrypt hashed) |
| created_at | DateTimeField |
| updated_at | DateTimeField |

### Book
| Field | Type |
|---|---|
| title | CharField |
| desc | TextField |
| uploaded_by | ForeignKey → User |
| users_who_like | ManyToManyField → User |
| created_at | DateTimeField |
| updated_at | DateTimeField |

---

## 🔗 Relationships

| Relationship | Type | Description |
|---|---|---|
| User → Books | One-to-Many | One user can upload many books |
| Users ↔ Books | Many-to-Many | Many users can favorite many books |

### ORM Examples
```python
book.uploaded_by                  # User who uploaded the book
user.books_uploaded.all()         # All books uploaded by a user
book.users_who_like.all()         # All users who favorited a book
user.liked_books.all()            # All books a user has favorited
```

---

## 🗺️ URL Routes

| URL | View | Description |
|---|---|---|
| `/` | index | Login & Register page |
| `/register/` | register | Handle registration POST |
| `/login/` | login | Handle login POST |
| `/logout/` | logout | Clear session |
| `/books/` | books | Main page — all books |
| `/books/add/` | add_book | Add a new book |
| `/books/<id>/` | book_detail | Book detail page |
| `/books/<id>/favorite/` | favorite | Add to favorites |
| `/books/<id>/unfavorite/` | unfavorite | Remove from favorites |
| `/books/<id>/edit/` | edit_book | Edit book (owner only) |
| `/books/<id>/delete/` | delete_book | Delete book (owner only) |
| `/my-favorites/` | my_favorites | User's favorite books list |

---

## ✅ Validations

### Registration
- First name: min 2 characters
- Last name: min 2 characters
- Email: valid format, must be unique
- Password: min 8 characters
- Confirm password: must match

### Book
- Title: min 2 characters
- Description: min 5 characters

---

## 📁 Project Structure

```
favorite_books/
│
├── favorite_books_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── books_app/
│   ├── models.py       # User, Book models + validators
│   ├── views.py        # All view functions
│   └── urls.py         # App URL patterns
│
├── templates/
│   ├── base.html       # Base template with navbar
│   ├── index.html      # Login & Register
│   ├── books.html      # Main page
│   ├── book_detail.html
│   ├── edit_book.html
│   └── my_favorites.html
│
└── README.md
```

---

## 👨‍💻 Author

**Ahmad Shweiki** — Full-Stack Development Student @ AXSOS Academy