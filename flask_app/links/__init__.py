from flask import Blueprint

links_bp = Blueprint("links", __name__)

from flask_app.links import routes
