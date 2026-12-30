from flask import Flask
from dotenv import load_dotenv
from pathlib import Path

# 1) Load .env BEFORE importing config
load_dotenv(Path(__file__).with_name(".env"))

from .extensions import db, migrate
from .config import config_map

def create_app(config_name="dev"):
    app = Flask(__name__)
    app.config.from_object(config_map[config_name])

    from .routes import main_bp
    app.register_blueprint(main_bp)
    db.init_app(app)
    migrate.init_app(app, db)
    print("DB URI:", app.config["SQLALCHEMY_DATABASE_URI"])
    return app