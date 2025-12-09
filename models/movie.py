from database import db


class Movie(db.Model):
    __tablename__ = "movies"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    year = db.Column(db.String(10))
    rating = db.Column(db.String(10))           # nota da OMDb (ex: "7.8")
    poster = db.Column(db.String(300))          # URL do pôster
    watched = db.Column(db.Boolean, default=False)
    my_rating = db.Column(db.Integer)           # avaliação pessoal (0 a 10)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "year": self.year,
            "rating": self.rating,
            "poster": self.poster,
            "watched": self.watched,
            "my_rating": self.my_rating,
        }

