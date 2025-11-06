from flask_wtf import FlaskForm
from wtforms import StringField, DateField
from wtforms.validators import DataRequired, Length

class NoteForm(FlaskForm):
    title = StringField('Título', validators=[
        DataRequired(message='El título es obligatorio'),
        Length(min=5, max=20, message='Debe tener entre 5 y 20 caracteres')
    ])
    
    content = StringField('Contenido', validators=[
        DataRequired(message='El contenido es obligatorio'),
        Length(min=10, max=30, message='Debe tener entre 10 y 30 caracteres')
    ])
    
    publication_date = DateField('Fecha de publicación', validators=[
        DataRequired(message='La fecha de publicación es obligatoria')
    ], format="%Y-%m-%d"
    )
    
    # submit = SubmitField('Crear Nota')