from flask import flash, redirect, render_template, request, url_for, session
from app import bcrypt
from app.models.user import User
from app.forms.user_forms import LoginForm

def login_user_service():
    
    form = LoginForm()
    
    if form.validate_on_submit():
        if request.method == 'POST':
            email = request.form.get("email", "")
            password = request.form.get("password", "")
            
            # # Verificar si el correo ya existe
            existing_user = User.query.filter_by(email=email).first()
            if existing_user:
                hashed_password = existing_user.password
                is_valid = bcrypt.check_password_hash(hashed_password, password)
                
                if is_valid:
                    session['email'] = email
                    return redirect(url_for("notes.home"))
                else:
                    flash("Datos incorrectos", "error")
            else:
                flash("Usuario no registrado", "error")
        
    return render_template('login.html', form=form)

def logout_user_service():
    form = LoginForm()
    session.pop('email', None)
    flash("Sesión cerrada correctamente", "success")
    return render_template('login.html', form=form)