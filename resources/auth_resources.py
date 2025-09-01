from flask import request
from flask_restful import Resource
from models.user import User
from database import db 
from flask_jwt_extended import create_access_token
from schemas.user_schema import UserSchema
from marshmallow import ValidationError

user_schema = UserSchema()

class RegisterResource(Resource):
    def post(self):
        json_data = request.get_json()
        if not json_data:
            return {"message":"No input data provided"}, 400 #Bad Request
        
        try:
            data = user_schema.load(json_data)
        except ValidationError as err:
            return err.messages, 422 #Unprocessable Entity

        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        role = data.get('role', 'viewer')

        if User.query.filter_by(email=email).first():
            return {"message": "Email already exists"}, 422#Conflict

        new_user = User(name=name, email=email, role=role)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        return {"message": "User Registered successfully"}, 201 #Created


class LoginResource(Resource):
    def post(Self):
        json_data= request.get_json()
        email=json_data.get('email')
        password = json_data.get('password')

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            access_token = create_access_token(identity=str(user.id))
            return {"access_token": access_token}, 200 #OK
        else:
            return {"message":"Invalid email or password"}, 401 #Unauthorized
