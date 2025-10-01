from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")
    
    db.init_app(app)
    
    # Importar modelos
    from app.models.note import Note
    
    # Registrar rutas
    from app.routes.notes import notes_bp
    app.register_blueprint(notes_bp)
    
    return app