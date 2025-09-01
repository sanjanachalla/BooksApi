import os #provies operating system related utilities like path handling
from dotenv import load_dotenv #load_dotenv from dotenv: Loads environment variables from a .env file into the process environment.

load_dotenv()

basepath = os.path.abspath(os.path.dirname(__file__))

class Config:
    SQLALCHEMY_DATABASE_URI= 'sqlite:///'+os.path.join(basepath,'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS=False
    JWT_SECRET_KEY= os.getenv('JWT_SECRET_KEY')
