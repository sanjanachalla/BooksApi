from marshmallow import fields, Schema

class BookSchema(Schema):
    id = fields.Int(dump_only=True)
    created_by = fields.Int(required=True)
    title = fields.Str(required=True)
    author = fields.Str(required=True)
    genre = fields.Str()
    published_date = fields.Date()
    price = fields.Float()
