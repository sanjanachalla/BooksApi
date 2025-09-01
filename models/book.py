from database import db

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(100), nullable=True)
    published_date = db.Column(db.Date, nullable=True)
    price = db.Column(db.Float, nullable=True)

    def __repr__(self):
        return f'<Book {self.title} by {self.author}>'

