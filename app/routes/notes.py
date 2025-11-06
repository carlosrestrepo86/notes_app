from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for
from app.models.note import Note
from app.services.note_service import about_service, contacto_service, create_note_service, delete_note_service, edit_note_service, home_service, info_service
from app.forms.note_forms import NoteForm
from app import db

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
    
# @notes_bp.route("/confirmacion")
# def confirmation():
#     return confirmation_service()
    
@notes_bp.route("/crear-nota", methods=['GET', 'POST'])
def create_note():
    form = NoteForm()
    
    if request.method == 'POST' and form.validate_on_submit():
        
        title = form.title.data
        content = form.content.data
        pub_date = form.publication_date.data
            
        create_note_service(db, title, content, pub_date)
            
        return redirect(url_for("notes.home"))   
    
    return render_template("note_form.html", form=form)
    
@notes_bp.route("/editar-nota/<int:id>", methods=['GET', 'POST'])
def edit_note(id: int):
    
    note_db = db.session.get(Note, id)
    if note_db is None:
        abort(404)
    
    form = NoteForm(obj=note_db)
    
    if request.method == 'POST' and form.validate_on_submit():
        form.populate_obj(note_db)
        title = form.title.data
        content = form.content.data
        pub_date = form.publication_date.data
        
        edit_note_service(db, note_db, title, content, pub_date)
            
        return redirect(url_for("notes.home"))
        
    return render_template("edit_note.html", form=form)

@notes_bp.route("/eliminar-nota/<int:id>", methods=['DELETE'])
def delete_note(id: int):
    note_db = db.session.get(Note, id)
    return delete_note_service(db, note_db)

# @notes_bp.route("/listar-notas", methods=['GET'])
# def list_notes():
#     return home_service()