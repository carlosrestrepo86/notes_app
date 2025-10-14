# 📝 Flask Notes App

Una aplicación web desarrollada durante un curso de Flask en Platzi con **Python**, **Flask** y **SQLite** que permite a los usuarios **registrarse, iniciar sesión y gestionar sus notas personales** (crear, ver, editar y eliminar).  
El proyecto está organizado bajo una arquitectura modular con **Modelos**, **Rutas (Blueprints)**, **Servicios** y **Pruebas unitarias**.

---

## 🚀 Características principales

- Registro e inicio de sesión de usuarios simple con correo y contraseña almacenados en base de datos.
- CRUD completo de notas (crear, leer, actualizar, eliminar).
- Base de datos SQLite integrada.
- Arquitectura modular: separación entre modelos, rutas y lógica de negocio.
- Pruebas unitarias con `unittest`.
- Formularios validados con WTForms.
- Plantillas HTML con Jinja2 y diseño básico con TailwindCSS (opcional).

---

## 🧩 Estructura del proyecto

```
flask-notes-app/
│
├── app/
│ ├── init.py                                                # Configuración e inicialización de la app.
│ ├── config.py  
│ │
│ ├── forms/                                                 # Clases utilizadas para las validaciones de los datos ingresados por el usuario.
│ │ ├── note_forms.py
│ │ ├── user_forms.py   
│ │                                         
│ ├── models/                                                # Modelos (ORM SQLAlchemy)
│ │ ├── init.py
│ │ ├── user.py
│ │ └── note.py
│ │
│ ├── routes/                                                # Blueprints o módulos de rutas
│ │ ├── init.py
│ │ ├── auth.py
│ │ └── notes.py
│ │
│ ├── services/                                              # Lógica de negocio separada de las rutas
│ │ ├── init.py
│ │ ├── auth_service.py
│ │ └── note_service.py
│ │
│ └── templates/                                             # Archivos HTML con Jinja2
│   ├── base.html
│   ├── edit_note.html
│   ├── home.html
│   ├── login.html
│   ├── note_form.html
│   └── register.html                                          
│
├── tests/                                                   # Achivos para probar lógica de negocio.
│ ├── init.py
│ └── test_notes.py
│
├── requirements.txt                                         # Dependencias del proyecto
├── main.py                                                  # Punto de entrada de la aplicación
└── README.md
```

## 📦 Instalar SQLite

1. Descargar desde:<br>
SQLite → https://sqlite.org/download.html

2. Realizar instalación.

## ⚙️ Instalación y configuración

1. Clonar el repositorio

```
git clone https://github.com/carlosrestrepo86/notes_app.git
```

2. Cambiar de rama

```
git checkout develop
```

3. Crear y activar entorno virtual

```
python -m venv venv

source venv/bin/activate   # En Linux/Mac
venv\Scripts\activate      # En Windows
```

4. Instalar dependencias

```
pip install -r requirements.txt
```

5. Inicializar la base de datos

```
flask shell
>>> from app import db
>>> db.create_all()
>>> exit()
```

6. Ejecutar la aplicación

```
flask run
```


🧪 Pruebas unitarias

Para ejecutar las pruebas de crear, editar y eliminar nota

```
python -m unittest .\tests\test_notes.py
```

🧰 Tecnologías utilizadas

Python 3.13+ <br>
Flask <br>
Flask-SQLAlchemy <br>
WTForms <br>
SQLite <br>
unittest <br>

