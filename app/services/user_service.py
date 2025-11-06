from flask import flash
from app.models.user import User
from app import db, bcrypt

def register_user_service(name, email, password):
    
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    
    
    user_db = User(
        user = name,
        email = email,
        password = hashed_password
    )
            
    db.session.add(user_db)
    db.session.commit()
    flash('Usuario registrado con éxito', 'success')
    
    return user_db