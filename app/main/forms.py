from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, EmailField
from wtforms.validators import DataRequired, Email


class NameForm(FlaskForm):
    name = StringField('Qual é o seu nome?', validators=[DataRequired()])
    email = EmailField('Qual é o seu email? (Envio de notificação de novo usuário?)?', validators=[DataRequired(), Email('Digite um email válido!')])
    submit = SubmitField('Submit')
