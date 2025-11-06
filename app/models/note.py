from app import db
from datetime import date

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False) # 100 caracteres máximo, false= Campo requerido
    content = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.Date, default=date.today())
    publication_date = db.Column(db.Date, nullable=False)
    
    def __repr__(self):
        return f"<Note {self.id}: {self.title}: {self.publication_date}>"