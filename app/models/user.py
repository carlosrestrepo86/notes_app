from app import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(20), nullable=False) # 20 caracteres máximo, false= Campo requerido
    email = db.Column(db.String(40), nullable=False, unique=True)
    password = db.Column(db.String(20), nullable=False)
    
    def __repr__(self):
        return f"<User {self.id}: {self.user}, {self.email},{self.password}>"