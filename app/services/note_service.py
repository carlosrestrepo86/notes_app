from datetime import datetime
from app import db
from flask import jsonify, redirect, render_template, request, url_for, flash
from app.models.note import Note
from app.forms.note_forms import NoteForm


def home_service():
    notes = Note.query.all()
    return render_template('home.html', notes=notes, today=datetime.now())

def about_service():
    return "API REST para gestionar notas: permite crear, obtener, actualizar y eliminar notas de texto de forma sencilla."

def contacto_service():
    if request.method == "POST":
        return "Formulario diligenciado correctamente", 201 # Creado
    return "Página de contacto"

def info_service():
    data = {
        "nombre": "Notes App",
        "version": "1.1.1"
    }
    return jsonify(data), 200

def confirmation_service():
    title = request.args.get("title", "No encontrada")
    content = request.args.get("content", "No encontrada")
    return render_template("confirmation.html", title=title, content=content)

def create_note_service():
    
    form = NoteForm()
    
    if request.method == 'POST':
        
        if form.validate_on_submit():
            title = request.form.get("title", "")
            content = request.form.get("content", "")
            pub_date = datetime.strptime(request.form.get("publication_date", ""), "%Y-%m-%d")
            
            note_db = Note(
                title=title,
                content=content,
                publication_date=pub_date
            )
            db.session.add(note_db)
            db.session.commit()
            flash("Nota creada", "success")
            return redirect(url_for("notes.home"))
        
        return render_template("note_form.html", form=form)
    
    return render_template("note_form.html", form=form)

def edit_note_service(id):
    
    note_db = Note.query.get_or_404(id)
    form = NoteForm(obj=note_db)
    
    if request.method == 'POST':
        
        if form.validate_on_submit():
            form.populate_obj(note_db)
            title = request.form.get("title", "")
            content = request.form.get("content", "")
            pub_date = datetime.strptime(request.form.get("publication_date", ""), "%Y-%m-%d")
            
            note_db.title = title
            note_db.content = content
            note_db.publication_date = pub_date
            
            db.session.commit()
            flash("Nota editada", "success")
            return redirect(url_for("notes.home"))
        
        return render_template("edit_note.html", form=form)
    
    return render_template("edit_note.html", form=form)

def delete_note_service(id):
    note_db = Note.query.get_or_404(id)
    
    db.session.delete(note_db)
    db.session.commit()
    
    return jsonify({"message": "Nota Eliminada"}), 200
