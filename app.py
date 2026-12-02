from flask import Flask, render_template, request, redirect
from database import UserDatabase
from validators import is_valid_id, is_valid_name, is_valid_phone, is_valid_email

app = Flask(__name__)

@app.route("/")
def home():
    db = UserDatabase("users.db")
    users = db.get_all_users()
    db.close()
    return render_template("index.html", message="Test", users= users)


@app.route("/add", methods=["POST","GET"])
def add():
    if request.method == "POST":
        user_id = request.form["user_id"]
        name = request.form["name"]
        phone_number = request.form["phone_number"]
        email = request.form["email"]
        if not is_valid_id(user_id):
            return render_template("add.html", error="Please enter a valid ID number.")
        if not is_valid_name(name):
            return render_template("add.html", error="Please enter a valid Name.")
        if not is_valid_phone(phone_number):
            return render_template("add.html", error="Please enter a valid Phone number.")
        if not is_valid_email(email):
            return render_template("add.html", error="Please enter a valid Email.")        
        db = UserDatabase("users.db")
        db.insert_user(user_id, name, phone_number, email)
        db.close()
        return redirect("/")
    return render_template("add.html")
