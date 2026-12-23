from flask import Flask
from dotenv import load_dotenv
from flask_migrate import Migrate
from sqlalchemy.engine import URL
from commands import register_commands
from extensions import db
from controllers.note_controller import note_bp
from controllers.category_controller import category_bp
from controllers.index_controller import index_bp
import os

load_dotenv()


def create_app():
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="templates/assets",
        static_url_path="/assets"
    )

    # URL.create escapes special characters (@, /, #) in the password
    app.config['SQLALCHEMY_DATABASE_URI'] = URL.create(
        "mysql+pymysql",
        username=os.getenv('MYSQL_USER'),
        password=os.getenv('MYSQL_PASSWORD'),
        host=os.getenv('MYSQL_HOST', 'localhost'),
        port=int(os.getenv('MYSQL_PORT', '3306')),
        database=os.getenv('MYSQL_DB'),
    ).render_as_string(hide_password=False)
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    Migrate(app, db)
    register_commands(app)

    app.register_blueprint(note_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(index_bp)

    return app


app = create_app()
