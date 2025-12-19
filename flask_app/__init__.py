from flask import Flask
from flask_app.config import Config
from flask_app.extensions import mongo, login_manager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    mongo.init_app(app)
    login_manager.init_app(app)

    # Register blueprints
    from flask_app.auth.routes import auth_bp
    from flask_app.links.routes import links_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(links_bp)

    return app
