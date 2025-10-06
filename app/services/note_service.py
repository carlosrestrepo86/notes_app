from datetime import datetime
from app import db
from flask import jsonify, redirect, render_template, request, url_for
from app.models.note import Note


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
    if request.method == 'POST':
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
        
        return redirect(url_for("notes.home"))
    return render_template("note_form.html")

def edit_note_service(id):
    note_db = Note.query.get_or_404(id)
    
    if request.method == 'POST':
        title = request.form.get("title", "")
        content = request.form.get("content", "")
        pub_date = datetime.strptime(request.form.get("publication_date", ""), "%Y-%m-%d")
        
        note_db.title = title
        note_db.content = content
        note_db.publication_date = pub_date
        
        db.session.commit()
        
        return redirect(url_for("notes.home"))
    
    return render_template("edit_note.html", note=note_db)

def delete_note_service(id):
    print("Eliminar......")
    note_db = Note.query.get_or_404(id)
    
    db.session.delete(note_db)
    db.session.commit()
    
    return redirect(url_for("notes.home"))

def confirm_delete_service(id: int):
    note_db = Note.query.get_or_404(id)
    
    return render_template("confirm_delete.html", note=note_db)