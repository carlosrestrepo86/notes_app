from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Length, Email, EqualTo

class RegisterForm(FlaskForm):
    name = StringField('Nombre', validators=[
        DataRequired(message='El nombre es obligatorio'),
        Length(min=3, max=20, message='Debe tener entre 3 y 20 caracteres')
    ])
    
    email = StringField('Correo', validators=[
        DataRequired(message='El correo es obligatorio'),
        Email(message='Debe ser un correo valido')
    ])
    
    password = PasswordField('Contraseña', validators=[
        DataRequired(message='La contraseña es obligatoria'),
        Length(min=6, message='Debe tener al menos 6 caracteres')
    ])
    
    confirm_password = PasswordField('Confirmar contraseña', validators=[
        DataRequired(),
        EqualTo('password', message='Las contraseñas no coinciden')
    ])
    
    submit = SubmitField('Registrarse')
    
class LoginForm(FlaskForm):
    email = StringField('Correo', validators=[
        DataRequired(message='El correo es obligatorio'),
        Email(message='Debe ser un correo valido')
    ])
    password = PasswordField('Contraseña', validators=[
        DataRequired(message='La contraseña es obligatoria'), 
        Length(min=6, message='Debe tener al menos 6 caracteres')
    ])
    
    submit = SubmitField('Iniciar sesión')
    