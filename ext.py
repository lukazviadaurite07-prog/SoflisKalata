from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager


app = Flask(__name__)


app.config["SECRET_KEY"] = "sru56u55stygjdt6jsxj56tt65tgws45@#"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)


login_manager = LoginManager(app)