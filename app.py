#imports
from flask import Flask, render_template, request, redirect
from database import UserDatabase
from validators import is_valid_id, is_valid_name, is_valid_phone, is_valid_email


app = Flask(__name__) #creating web app


@app.route("/") #connects the address / to the function below
def home():
    db = UserDatabase("users.db") #open connection to users.db
    users = db.get_all_users() #asks the database for all users sorted by id
    db.close() #closes connection
    return render_template("index.html", message="Test", users=users) #sends index.html to the browser with 2 values: message and users


@app.route("/add", methods=["POST", "GET"]) #accepts normal visits (GET) and form submits (POST)
def add():
    if request.method == "POST": #runs only when the form was submitted
        user_id = request.form["user_id"] #read the 4 fields typed in the form
        name = request.form["name"]
        phone_number = request.form["phone_number"]
        email = request.form["email"]
        if not is_valid_id(user_id): #if a check fails, show the form again with an error
            return render_template("add.html", error="Please enter a valid ID number.")
        if not is_valid_name(name):
            return render_template("add.html", error="Please enter a valid Name.")
        if not is_valid_phone(phone_number):
            return render_template("add.html", error="Please enter a valid Phone number.")
        if not is_valid_email(email):
            return render_template("add.html", error="Please enter a valid Email.")
        db = UserDatabase("users.db") #open connection
        saved = db.insert_user(user_id, name, phone_number, email) #True if saved, False if the id exists
        db.close() #close connection
        if not saved: #duplicate id: show the form again with an error
            return render_template("add.html", error="ID already in the list, choose a different number.")
        return redirect("/") #saved: go back to the home page
    return render_template("add.html") #normal visit: show the empty form


@app.route("/delete/<user_id>", methods=["POST"]) #user_id comes from the address, POST only
def delete(user_id):
    db = UserDatabase("users.db")
    db.delete_user(user_id)
    db.close()
    return redirect("/")
