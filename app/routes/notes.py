from flask import Blueprint, flash, redirect, session, url_for
from app.services.note_service import about_service, confirmation_service, contacto_service, create_note_service, delete_note_service, edit_note_service, home_service, info_service

notes_bp = Blueprint("notes", __name__)

@notes_bp.route("/")
def home():
    if 'email' not in session:
        flash("Para poder ver las notas debe iniciar sesión", "error")
        return redirect(url_for("auths.login_user"))
    return home_service()

@notes_bp.route("/acerca-de")
def about():
    return about_service()
    
@notes_bp.route("/contacto", methods=['GET', 'POST'])
def contacto():
    return contacto_service()
    
@notes_bp.route("/api/info")
def info():
    return info_service()
    
@notes_bp.route("/confirmacion")
def confirmation():
    return confirmation_service()
    
@notes_bp.route("/crear-nota", methods=['GET', 'POST'])
def create_note():
    return create_note_service()
    
@notes_bp.route("/editar-nota/<int:id>", methods=['GET', 'POST'])
def edit_note(id: int):
    return edit_note_service(id)

@notes_bp.route("/eliminar-nota/<int:id>", methods=['DELETE'])
def delete_note(id: int):
    return delete_note_service(id)

# @notes_bp.route("/listar-notas", methods=['GET'])
# def list_notes():
#     return home_service()