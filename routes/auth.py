
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from models import User

auth = Blueprint("auth", __name__)


# Login page
@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password_hash, password):

            session["user_id"] = user.user_id
            session["username"] = user.username
            session["role"] = user.role

            return redirect(url_for("dashboard"))

        flash("Invalid username or password!", "danger")

    return render_template("login.html")


# Logout
@auth.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("auth.login"))
