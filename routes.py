from unicodedata import category

from ext import app, db
from flask import render_template, redirect, flash, url_for
import os
from forms import RegisterForm, LoginForm, CreateProductForm, CommentForm
from models import Product, User, Comment
from flask_login import login_user, current_user, logout_user
from flask import render_template, redirect, flash, url_for, request  # ← Add request
profiles = [
    {"name": "Harry", "surname":"potter"},
    {"name": "severus", "surname": "snape"}
]

role = "admin"


@app.route("/product/<int:product_id>", methods=["GET", "POST"])
def product(product_id):
    product = Product.query.get(product_id)
    form = CommentForm()

    if request.method == "POST":
        print("Form submitted!")
        print(f"Form data: {form.data}")
        print(f"Form errors: {form.errors}")

    if form.validate_on_submit():
        print("✅ Form validation passed!")
        print(f"User authenticated: {current_user.is_authenticated}")  # ← ADD THIS
        print(f"Current user: {current_user}")  # ← ADD THIS

        if current_user.is_authenticated:
            print("✅ User is authenticated, saving comment...")
            new_comment = Comment(
                text=form.text.data,
                product_id=product_id,
                user_id=current_user.id
            )
            db.session.add(new_comment)
            db.session.commit()
            print("✅ Comment saved to database!")
            flash("კომენტარი დამატებულია!", "success")
            return redirect(url_for('product', product_id=product_id))
        else:
            print("❌ User is NOT authenticated!")
            flash("კომენტარის დამატებისთვის თქვენ უნდა იყოთ შესული", "danger")

    comments = Comment.query.filter_by(product_id=product_id).all()
    return render_template("product.html", product=product, form=form, comments=comments)


@app.route("/")
def home():
    products = Product.query.all()
    return render_template("index.html", products=products)

# @app.route("/product/<int:product_id>")
# def product(product_id):
#     product = Product.query.get(product_id)
#     return render_template("product.html", product=product)

@app.route("/profile/<int:profile_id>")
def profile(profile_id,):
    pass
    return render_template("profile.html")


@app.route("/about")
def about():
    return render_template("about.html", title="About")

@app.route("/login", methods=["GET", "POST"])
def login():
    form =LoginForm()
    if form.validate_on_submit():
        user = User.query.filter(User.username == form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("მოგესალმებით აქაუნთზე", "success")
            return redirect(url_for('home'))
        else:
            flash("მოხდა შეცდომა", "danger")
    return render_template("login.html", form=form)

@app.route("/register", methods=["GET", "POST"])
def register():
    form =RegisterForm()
    if form.validate_on_submit():
        new_user = User(username=form.username.data, password=form.password.data)

        db.session.add(new_user)
        db.session.commit()
        flash("თქვენ წარმატებით დარეგისტრირდით!", "success")
        return redirect("/login")

    return render_template("register.html", form=form)

@app.route("/logout")
def logout():
    logout_user()
    flash("თქვენ დატოვეთ თქვენი აქაუნთი", "danger")
    return redirect("/")


@app.route("/create_product", methods=["GET", "POST"])
def create_product():
    form = CreateProductForm()
    if form.validate_on_submit():
        new_product = Product(name=form.name.data, price=form.price.data)

        image = form.img.data
        img_location = os.path.join(app.root_path, "static", "photos", image.filename)
        image.save(img_location)

        new_product.image = image.filename

        db.session.add(new_product)
        db.session.commit()
        return redirect("/")

    return render_template("create_product.html", form=form, role=role)


@app.route("/delete_product/<int:product_id>")
def delete_product(product_id):
    product = Product.query.get(product_id)

    Comment.query.filter_by(product_id=product_id).delete()

    db.session.delete(product)
    db.session.commit()

    return redirect("/")

@app.route("/update_product/<int:product_id>", methods=["GET", "POST"])
def update_product(product_id):
    product = Product.query.get(product_id)
    form = CreateProductForm(name=product.name, price=product.price)
    if form.validate_on_submit():
        product.name = form.name.data
        product.price = form.price.data

        db.session.commit()

        flash("ქვენ წარმატებით შეცვალეთ პროდუქტის მახასიათებლები.")
        return redirect("/")

    return render_template("create_product.html", form=form)

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html", title="Not found"), 404

@app.context_processor
def inject_user():
    return {'current_user': current_user}