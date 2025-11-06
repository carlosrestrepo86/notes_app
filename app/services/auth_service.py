from flask import flash, render_template, session
from app import bcrypt
from app.models.user import User
from app.forms.user_forms import LoginForm

def login_user_service(email, password):
    # Verificar si el correo ya existe
    existing_user = User.query.filter_by(email=email).first()
    
    if existing_user:
        hashed_password = existing_user.password
        is_valid = bcrypt.check_password_hash(hashed_password, password)
        print(is_valid) 
        if is_valid:
            session['email'] = email
        else:
            flash("Datos incorrectos", "error")
    else:
        flash("Usuario no registrado", "error")
    return existing_user
    
def logout_user_service():
    form = LoginForm()
    session.pop('email', None)
    flash("Sesión cerrada correctamente", "success")
    return render_template('login.html', form=form)