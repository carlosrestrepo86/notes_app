from datetime import date
import unittest
from app import create_app, db
from app.models.note import Note

class NoteTests(unittest.TestCase):
    # Se ejecuta cada vez que realicemos una prueba
    def setUp(self):
        self.app = create_app("app.config.TestConfig")
        self.client = self.app.test_client() # Hacer request como si fuera navegador
        self.app.config
        
        # Crear la base de datos
        with self.app.app_context(): # Crear un contexto de la aplicación
            db.create_all()
    
    # Se ejecuta al final y limpia todo lo de la prueba
    # def tearDown(self):
    #     with self.app.app_context():
    #         db.drop_all()
            
    def test_1_create(self):
        with self.app.app_context(): 
            with self.app.test_request_context(): # Contexto de request — como session, flash, redirect, url_for, etc.
                
                title="Nueva prueba"
                content="Esta prueba es con post"
                pub_date = date(2025, 10, 4)
                
                # Simulamos un POST con datos de formulario
                response = self.client.post(
                    "/crear-nota",
                    data={"title": title, "content": content, "publication_date": pub_date},
                    follow_redirects=True
                )

                # Verificamos que la respuesta sea exitosa
                self.assertEqual(response.status_code, 200)
            
                note = Note.query.first()
                
                # Validar que dos campos sean iguales
                self.assertEqual(note.title, title)
                self.assertEqual(note.content, content)
                self.assertEqual(note.created_at, date.today())
                self.assertEqual(note.publication_date, pub_date)
    
    def test_2_edit(self):
        with self.app.app_context():
            with self.app.test_request_context():
                
                # note_db = db.session.get(Note, 10)
                
                title="Prueba editada"
                content="Esta prueba fue editada"
                pub_date = date(2025, 10, 5)
                
                # Simulamos un POST con datos de formulario
                response = self.client.post(
                    "/editar-nota/1",
                    data={"title": title, "content": content, "publication_date": pub_date},
                    follow_redirects=True
                )

                # Verificamos que la respuesta sea exitosa
                self.assertEqual(response.status_code, 200)
                
                note = db.session.get(Note, 1)
                
                # Validar que dos campos sean iguales
                self.assertEqual(note.title, title)
                self.assertEqual(note.content, content)
                self.assertEqual(note.created_at, date.today())
                self.assertEqual(note.publication_date, pub_date)
                
    def test_3_delete(self):
        with self.app.app_context():
            with self.app.test_request_context(): 
                
                response = self.client.delete("/eliminar-nota/1")
                self.assertEqual(response.status_code, 200)
                