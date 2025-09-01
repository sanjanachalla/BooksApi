from flask import request
from flask_restful import Resource
from models.book import Book
from models.user import User
from database import db
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError
from schemas.book_schema import BookSchema

book_schema = BookSchema()
books_schema = BookSchema(many=True)


class BookListResource(Resource):
    @jwt_required()
    def get(self):
            # Filtering parameters
        args = request.args
        title = args.get('title')
        author = args.get('author')
        genre = args.get('genre')

        query = Book.query
        if title:
            query = query.filter(Book.title.like(f'%{title}%'))
        if author:
            query = query.filter(Book.author.like(f'%{author}%'))
        if genre:
            query = query.filter(Book.genre.like(f'%{genre}%'))

        books = query.all()
        return books_schema.dump(books), 200

    @jwt_required()
    def post(self):
        # Current user
        try:
            current_user_id = int(get_jwt_identity())
        except (TypeError, ValueError):
            return {"message": "Invalid token identity"}, 401

        user = User.query.get(current_user_id)
        if not user:
            return {"message": "User not found for current token"}, 401

        if user.role not in {'author', 'admin'}:
            return {"message": "Permission denied. Only authors and admins can add books."}, 403

        json_data = request.get_json() or {}
        # Force created_by from token (don’t trust client)
        json_data['created_by'] = current_user_id

        try:
            book_data = book_schema.load(json_data)  # validates & parses dates
        except ValidationError as err:
            # 422 Unprocessable Entity is standard for validation errors
            return err.messages, 422

        new_book = Book(**book_data)
        db.session.add(new_book)
        db.session.commit()

        return book_schema.dump(new_book), 201


class BookResource(Resource):
    @jwt_required()
    def get(self, book_id):
        book = Book.query.get(book_id)
        if not book:
            return {"message": "Book not found"}, 404
        return book_schema.dump(book), 200

    @jwt_required()
    def put(self, book_id):
        book = Book.query.get(book_id)
        if not book:
            return {"message": "Book not found"}, 404

        try:
            current_user_id = int(get_jwt_identity())
        except (TypeError, ValueError):
            return {"message": "Invalid token identity"}, 401

        user = User.query.get(current_user_id)
        if not user:
            return {"message": "User not found for current token"}, 401

        # Authors can only edit their own books; admins can edit any
        if user.role == 'author' and book.created_by != current_user_id:
            return {"message": "Permission denied. Authors can only update their own books."}, 403
        if user.role not in {'author', 'admin'}:
            return {"message": "Permission denied. Only authors and admins can update books."}, 403

        json_data = request.get_json() or {}
        try:
            # partial=True allows sending only fields you want to change
            book_data = book_schema.load(json_data, partial=True)
        except ValidationError as err:
            return err.messages, 422

        # Don’t allow changing ownership
        book_data.pop('created_by', None)

        # Apply updates
        for key, value in book_data.items():
            setattr(book, key, value)

        db.session.commit()
        return book_schema.dump(book), 200

    @jwt_required()
    def delete(self, book_id):
        book = Book.query.get(book_id)
        if not book:
            return {"message": "Book not found"}, 404

        try:
            current_user_id = int(get_jwt_identity())
        except (TypeError, ValueError):
            return {"message": "Invalid token identity"}, 401

        user = User.query.get(current_user_id)
        if not user:
            return {"message": "User not found for current token"}, 401

        # Authors can delete their own books; admins can delete any
        if not (user.role == 'admin' or (user.role == 'author' and book.created_by == current_user_id)):
            return {"message": "Permission denied. You can only delete your own books, or an admin can delete any book."}, 403

        db.session.delete(book)
        db.session.commit()
        return '', 204
