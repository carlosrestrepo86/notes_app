from flask import Blueprint, redirect, render_template, request, url_for
from app.forms.user_forms import LoginForm
from app.services.auth_service import login_user_service, logout_user_service

auth_bp = Blueprint("auths", __name__)

@auth_bp.route("/login", methods=['POST', 'GET'])
def login_user():
    
    form = LoginForm()
    
    if form.validate_on_submit() and request.method == 'POST':
        email = form.email.data
        password = form.password.data
        
        login_user_service(email, password)
        
        return redirect(url_for("notes.home"))
            
    return render_template('login.html', form=form)
    

@auth_bp.route('/logout')
def logout_user():
    return logout_user_service()