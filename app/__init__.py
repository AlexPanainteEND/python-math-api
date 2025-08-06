from flask import Flask
from .db import db
from app.controllers.math_controller import math_bp


def create_app():
    app = Flask(__name__)

    # Base SQL config
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///math_requests.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Init Database
    db.init_app(app)

    # Register blueprint
    app.register_blueprint(math_bp)

    return app
