
from flask import Blueprint
from app.services.user_service import register_user_services

users_bp = Blueprint("users", __name__)

@users_bp.route("/registrar-usuario", methods=['GET', 'POST'])
def register_user():
    return register_user_services()