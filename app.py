from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

lista_notas = [
    {
        "nombre": "Carlos",
        "descripción": "Esta es una prueba",
        "fecha_creacion": "23-10-24"
    },
    {
        "nombre": "Andres",
        "descripción": "Esta es una prueba nueva",
        "fecha_creacion": "23-10-25"
    },
    {
        "nombre": "Pedro",
        "descripción": "Esta no es una prueba",
        "fecha_creacion": "23-10-21"
    }
]

@app.route("/notas", methods=['GET', 'POST'])
def notas():
    if request.method == "GET":
        return lista_notas, 200
    return "Error"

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