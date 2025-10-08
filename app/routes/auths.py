from flask import Blueprint
from app.services.auth_service import login_user_service, logout_user_service

auth_bp = Blueprint("auths", __name__)

@auth_bp.route("/login", methods=['POST', 'GET'])
def login_user():
    return login_user_service()

@auth_bp.route('/logout')
def logout_user():
    return logout_user_service()