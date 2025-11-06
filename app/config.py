import os

# Carpeta raíz del proyecto (subiendo un nivel desde app/)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

DB_FILE_PATH = os.path.join(
    BASE_DIR,
    "notes.sqlite"
)

# Configuración de SQLAlchemy
class Config:
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{DB_FILE_PATH}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False # Solo logs mios
    SECRET_KEY = "this-is-not-secret"

class TestConfig:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///test_notes.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False # Solo logs mios
    SECRET_KEY = "this-is-not-secret"
    TESTING = True
    WTF_CSRF_ENABLED = False # Desactivar CSRF