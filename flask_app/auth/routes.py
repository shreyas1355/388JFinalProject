from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from bson.objectid import ObjectId
from flask_app.auth import auth_bp
from flask_app.auth.forms import RegisterForm, LoginForm
from flask_app.extensions import mongo, login_manager

class User(UserMixin):
    def __init__(self, user):
        self.id = str(user["_id"])
        self.username = user["username"]

@login_manager.user_loader
def load_user(user_id):
    user = mongo.db.users.find_one({"_id": ObjectId(user_id)})    
    return User(user) if user else None

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        existing_user = mongo.db.users.find_one({
        "$or": [
                {"username": form.username.data},
                {"email": form.email.data}
            ]
        })
        
        if existing_user:
            flash("Username or email already exists")
            return redirect(url_for("auth.register"))

        mongo.db.users.insert_one({
            "username": form.username.data,
            "email": form.email.data,
            "password": generate_password_hash(form.password.data)
        })
        flash("Registration successful!")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html", form=form)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = mongo.db.users.find_one({"username": form.username.data})
        if user and check_password_hash(user["password"], form.password.data):
            login_user(User(user))
            return redirect(url_for("links.index"))
        flash("Invalid credentials")

    return render_template("auth/login.html", form=form)

@auth_bp.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
