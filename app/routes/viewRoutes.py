from flask import Blueprint, request, render_template

# Blueprint name should be a valid string (not a path)
viewRoutes = Blueprint("views", __name__, template_folder="templates")


@viewRoutes.route("/login", methods=["GET"])
def login():
    return render_template("auth/login.html")  # no ./ prefix


@viewRoutes.route("/signup", methods=["GET"])
def signup():
    return render_template("auth/signup.html")  # no ./ prefix
