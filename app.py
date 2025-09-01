from flask import Flask , jsonify
from database import db
from config import Config
from routes.auth_routes import auth_bp
from routes.book_routes import book_bp
from flask_jwt_extended import JWTManager
from models.user import bcrypt as user_bcrypt




def create_app():
    app=Flask(__name__)   # create Flask app instance
    app.config.from_object(Config) # Load configuration settings from Config class
    db.init_app(app)   # Initialize the database with the app

    jwt = JWTManager(app)  # Initialize JWT Manager for handling JSON Web Tokens
    user_bcrypt.init_app(app) # Initialize Bcrypt for password hashing

    @app.route('/') 
    def home():
        return jsonify(message="Welcome to the Books Api"), 200

    app.register_blueprint(auth_bp,url_prefix='/auth')  # Register the authentication blueprint
    app.register_blueprint(book_bp, url_prefix='/api')
    return app

#running behaviour
#checks if the script is being run directly(not imported)
if __name__ == '__main__':
    app = create_app() #create app instance
    with app.app_context(): # Create database tables within the app context
        db.create_all()
    app.run(debug=True)
