from app import db
from datetime import datetime, UTC

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False) # 100 caracteres máximo, false= Campo requerido
    content = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(UTC))
    publication_date = db.Column(db.DateTime, nullable=False)
    
    def __repr__(self):
        return f"<Note {self.id}: {self.title}: {self.publication_date}>"