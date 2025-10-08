from flask import flash, jsonify, redirect, render_template, request, url_for
from app.models.user import User
from app import db, bcrypt
from app.forms.user_forms import RegisterForm

def register_user_service():
    
    form = RegisterForm()
    
    if form.validate_on_submit():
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
            
            flash('Usuario registrado con éxito', 'success')
            
            return redirect(url_for("notes.home"))
        
    return render_template('register.html', form=form)


    