from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")
    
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