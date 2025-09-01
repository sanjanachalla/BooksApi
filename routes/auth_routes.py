from flask import Blueprint #A way to organize a Flask app into modular components. It allows you to group related routes
from flask_restful import Api # this wraps a Blueprint and provides a simple way to add RESTful resources (endpoints) with HTTP methods.
from resources.auth_resources import RegisterResource, LoginResource # importing the api resources.

auth_bp = Blueprint('user_bp', __name__) #A new Blueprint object named 'user_bp'.
api = Api(auth_bp) #An Api object is created, wrapping the Blueprint.

api.add_resource(RegisterResource, '/register') # Route for user registration
api.add_resource(LoginResource, '/login') # Route for user login
