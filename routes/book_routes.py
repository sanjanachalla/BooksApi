from flask import Blueprint
from flask_restful import Api
from resources.auth_resources import BookListResource, BookResource

book_bp = Blueprint('book_bp', __name__)
api = Api(book_bp)

api.add_resource(BookListResource, '/books')
api.add_resource(BookResource, '/books/<int:book_id>')

