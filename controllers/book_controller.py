from flask import Blueprint, render_template, request, redirect, url_for
from models import db, Book

book_bp = Blueprint("book", __name__)

@book_bp.route("/")
def view_books():
    books = Book.query.all()
    return render_template("view_books.html", books=books)

@book_bp.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        new_book = Book(
            title=request.form["title"],
            author=request.form["author"],
            price=float(request.form["price"])
        )
        db.session.add(new_book)
        db.session.commit()
        return redirect(url_for("book.view_books"))
    return render_template("add_book.html")

@book_bp.route("/delete/<int:id>")
def delete_book(id):
    book = Book.query.get_or_404(id)
    db.session.delete(book)
    db.session.commit()
    return redirect(url_for("book.view_books"))

@book_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_book(id):
    book = Book.query.get_or_404(id)

    if request.method == "POST":
        book.title = request.form["title"]
        book.author = request.form["author"]
        book.price = float(request.form["price"])
        db.session.commit()
        return redirect(url_for("book.view_books"))

    return render_template("edit_book.html", book=book)
