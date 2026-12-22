from flask_sqlalchemy import SQLAlchemy  # pyright: ignore[reportMissingImports]
from flask_migrate import Migrate  # pyright: ignore[reportMissingImports,reportMissingModuleSource]

db = SQLAlchemy()
migrate = Migrate()
