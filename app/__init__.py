
from flask import Flask
from config import Config
from app.routes.main import main_bp
from app.routes.generator import generator_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    app.register_blueprint(main_bp)
    app.register_blueprint(generator_bp)

    return app
