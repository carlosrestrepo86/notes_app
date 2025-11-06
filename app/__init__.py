from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from app.config import Config

db = SQLAlchemy()
bcrypt = Bcrypt()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    db.init_app(app)
    bcrypt.init_app(app)
    
    # Registrar rutas
    from app.routes.notes import notes_bp
    from app.routes.users import users_bp
    from app.routes.auths import auth_bp
    app.register_blueprint(notes_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(auth_bp)
    
    return app