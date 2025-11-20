from flask import Flask
from .extensions import db, migrate
from .auth.route.user_routes import user_bp
import yaml
import os


def create_app():
    app = Flask(__name__)

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_dir, "config", "app.yml")

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    app.config["SECRET_KEY"] = config["flask"]["SECRET_KEY"]
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"mysql+pymysql://{config['mysql']['user']}:{config['mysql']['password']}"
        f"@{config['mysql']['host']}:{config['mysql']['port']}/"
        f"{config['mysql']['database']}?charset=utf8mb4"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(user_bp, url_prefix="/api/users")

    @app.get("/")
    def index():
        return {"message": "Backend is running"}

    return app
