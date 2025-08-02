from flask import Flask
from dotenv import load_dotenv

def create_app():
    load_dotenv() # Memuat variabel dari file .env
    app = Flask(__name__)

    from . import routes
    app.register_blueprint(routes.main_bp)

    return app