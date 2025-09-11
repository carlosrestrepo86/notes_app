from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    role = "admin"
    notes = ["n1", "n2", "n3", "n4"]
    return render_template('index.html', role=role, notes=notes)

@app.route("/acerca-de")
def about():
    return "API REST para gestionar notas: permite crear, obtener, actualizar y eliminar notas de texto de forma sencilla."

@app.route("/contacto", methods=['GET', 'POST'])
def contacto():
    if request.method == "POST":
        return "Formulario diligenciado correctamente", 201 # Creado
    return "Página de contacto"

@app.route("/api/info")
def info():
    data = {
        "nombre": "Notes App",
        "version": "1.1.1"
    }
    return jsonify(data), 200