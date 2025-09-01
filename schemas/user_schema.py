from marshmallow import Schema, fields, validate

class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2))
    email = fields.Str(required=True)
    password = fields.Str(required=True, validate=validate.Length(min=8))
    role = fields.Str(load_default='viewer', validate=validate.OneOf(['viewer', 'author', 'admin']))
    