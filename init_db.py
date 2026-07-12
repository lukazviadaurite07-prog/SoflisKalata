from ext import db, app
from models import Product, User, Comment

with app.app_context():

    db.drop_all()
    db.create_all()
    print("ბაზა წარმატებით შეიქმნა")