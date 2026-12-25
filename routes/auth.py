from flask import Blueprint, render_template, request, redirect
from flask_login import login_user, logout_user
from extensions import db, bcrypt
from models.user import User

auth = Blueprint("auth", __name__)


# ---------------- REGISTER ---------------- #

@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return "Passwords do not match!"

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered!"

        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        user = User(
            fullname=fullname,
            email=email,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")


# ---------------- LOGIN ---------------- #

@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and bcrypt.check_password_hash(user.password, password):

            login_user(user)

            return redirect("/dashboard")

        else:
            return "Invalid Email or Password"

    return render_template("login.html")


# ---------------- LOGOUT ---------------- #

@auth.route("/logout")
def logout():

    logout_user()

    return redirect("/")
