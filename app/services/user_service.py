from flask import jsonify, redirect, render_template, request, url_for
from app.models.user import User
from app import db, bcrypt

def register_user_services():
    
    if request.method == 'POST':
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        
        # Verificar si el correo ya existe
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return jsonify({"error": "El correo ya está registrado"}), 400
        
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        
        user_db = User(
            user = name,
            email = email,
            password = hashed_password
        )
        
        db.session.add(user_db)
        db.session.commit()
        
        return redirect(url_for("notes.home"))
        
    return render_template('register.html')

    