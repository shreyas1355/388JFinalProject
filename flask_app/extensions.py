from flask_pymongo import PyMongo
from flask_login import LoginManager
from werkzeug.security import generate_password_hash, check_password_hash

mongo = PyMongo()
login_manager = LoginManager()

login_manager.login_view = "auth.login"
