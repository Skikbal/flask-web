from flask import Blueprint, request, render_template
from app.controllers.authController import loginHanler

authRoutes = Blueprint("auth", __name__, template_folder="templates")


@authRoutes.route("/login", methods=["GET", "POST"])
def login():
    return loginHanler()
