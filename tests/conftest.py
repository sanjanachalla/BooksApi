import pytest 
from app import create_app # Import the create_app function from your Flask application
from database import db # Import the database instance
import os 

@pytest.fixture(scope='session') ### Create a test mode for flask app
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI":'sqlite:///:memory:',# using an in-memory database for testing
        "JWT_SECRET_KEY":"test-secret" # secret key for JWT
    })

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture(scope='session') # Create a test client for the Flask application
def client(app):
    return app.test_client() 

@pytest.fixture(scope='session') # Create a database session for the tests
def db_session(app):
    with app.app_context(): # Create a new database session
        yield db.session

