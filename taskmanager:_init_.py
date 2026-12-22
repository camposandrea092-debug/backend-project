from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from .config import DevelopmentConfig, TestingConfig, ProductionConfig
from flask import Blueprint, current_app
load_dotenv()

db = SQLAlchemy()
migrate = Migrate()

CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(CONFIGS.get(config_name, DevelopmentConfig))
    db.init_app(app)
    migrate.init_app(app, db)

    from .routes import main
    app.register_blueprint(main)

    return app

