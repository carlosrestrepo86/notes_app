from flask import jsonify, redirect, render_template, request, url_for
from app.models.user import User
from app import db, bcrypt

def register_user_service():
    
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

def login_user_service():
    if request.method == 'POST':
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        
        # # Verificar si el correo ya existe
        existing_user = User.query.filter_by(email=email).first()
        if not existing_user:
            return jsonify({"error": "Usuario no registrado"}), 404
        
        hashed_password = existing_user.password
        
        is_valid = bcrypt.check_password_hash(hashed_password, password)
        
        if is_valid:
            return redirect(url_for("notes.list_notes"))
        else:
            return jsonify({"error": "Verifique los datos"}), 401
        
    return render_template('login.html')

    