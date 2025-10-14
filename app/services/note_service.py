from datetime import date
from flask import flash, jsonify, render_template, request
from app.models.note import Note

def home_service():
    notes = Note.query.all()
    return render_template('home.html', notes=notes, today=date.today())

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

# def confirmation_service():
#     title = request.args.get("title", "No encontrada")
#     content = request.args.get("content", "No encontrada")
#     return render_template("confirmation.html", title=title, content=content)

def create_note_service(db, title, content, pub_date):
    note_db = Note(
        title=title,
        content=content,
        publication_date=pub_date
    )
    
    db.session.add(note_db)
    db.session.commit()
    flash("Nota creada correctamente", "success")
    
    return note_db

def edit_note_service(db, note_db, title, content, pub_date):
     
     note_db.title = title
     note_db.content = content
     note_db.publication_date = pub_date
     
     db.session.commit()
     flash("Nota editada correctamente", "success")
     
     return note_db
 
def delete_note_service(db, note_db):
    
    db.session.delete(note_db)
    db.session.commit()
    
    return jsonify({"message": "Nota Eliminada"}), 200
