from flask_login import UserMixin
from datetime import datetime
from . import db, login_manager
from bson.objectid import ObjectId

from mongoengine import (
    StringField,
    EmailField,
    ReferenceField,
    FileField,
)


# Flask-Login user loader: load by username (we return username from get_id())
@login_manager.user_loader
def load_user(user_id):
    """
    user_id here is the string returned by User.get_id()
    (we use username as the unique id string).
    """
    return User.objects(username=user_id).first()


class User(db.Document, UserMixin):
    """
    User document
    - username: required, unique, 1..40
    - email: required, unique
    - password: required (store hashed string)
    - profile_pic: optional FileField (GridFS)
    """
    meta = {"collection": "users"}

    username = StringField(required=True, unique=True, min_length=1, max_length=40)
    email = EmailField(required=True, unique=True)
    password = StringField(required=True)
    profile_pic = FileField()  # optional; stores binary data in GridFS

    def get_id(self):
        """
        Flask-Login expects get_id() to return a unique string for the user.
        We use the username as that unique string (per project spec).
        """
        return str(self.username)


class Review(db.Document):
    """
    Review document
    - commenter: Reference to User (required)
    - content: required, min 5, max 500
    - date: required string (we store formatted date string)
    - imdb_id: required, length 9
    - movie_title: required, min 1, max 100
    """
    meta = {"collection": "reviews"}

    commenter = ReferenceField(User, required=True)
    content = StringField(required=True, min_length=5, max_length=500)
    date = StringField(required=True)  # stored as a formatted string, e.g. from utils.current_time()
    imdb_id = StringField(required=True, min_length=9, max_length=9)
    movie_title = StringField(required=True, min_length=1, max_length=100)