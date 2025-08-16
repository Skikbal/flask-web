from flask import Flask


def create_app():
    app = Flask(__name__)

    # import routes blue print
    from app.routes.viewRoutes import viewRoutes
    from app.routes.authRoutes import authRoutes

    app.register_blueprint(viewRoutes)
    app.register_blueprint(authRoutes, url_prefix="/api/v1/auth")
    return app
