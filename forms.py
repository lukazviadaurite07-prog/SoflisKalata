from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, RadioField, SubmitField, FileField, FloatField


class RegisterForm(FlaskForm):
    username = StringField("შეიყვანე იუზერნეიმი")
    password = PasswordField("შეიყვანე პაროლი")
    repeat_password = PasswordField("გაიმეორე პაროლი")

    submit = SubmitField()

class CreateProductForm(FlaskForm):
    img = FileField("პროდუქტის ფოტო")
    name = StringField("პროდუქტის სახელი")
    price = FloatField("პროდუქტის ფასი")

    submit = SubmitField()


class LoginForm(FlaskForm):
    username = StringField("შეიყვანეთ სახელი")
    password = PasswordField("შეიყვანეთ პაროლი")
    repeat_password = PasswordField("გაიმეორეთ პაროლი")

    submit = SubmitField()


class CommentForm(FlaskForm):
    text = StringField("კომენტარის გაკეთება")

    submit = SubmitField()

