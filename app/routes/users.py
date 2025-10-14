from flask import Blueprint, flash, redirect, render_template, request, url_for
from app.forms.user_forms import RegisterForm
from app.models.user import User
from app.services.user_service import register_user_service

users_bp = Blueprint("users", __name__)

@users_bp.route("/registrar-usuario", methods=['GET', 'POST'])
def register_user():
    
    form = RegisterForm()
    
    if form.validate_on_submit() and request.method == 'POST':
        name = form.name.data
        email = form.email.data
        password = form.password.data
            
        # Verificar si el correo ya existe
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('El correo ya esta registrado', 'error')
            
        register_user_service(name, email, password)
            
        return redirect(url_for("notes.home"))
        
    return render_template('register.html', form=form)