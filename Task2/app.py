from flask import Flask as flask, render_template, request, url_for, redirect
from dotenv import load_dotenv
from pymongo import MongoClient
import os
from pymongo.errors import PyMongoError


load_dotenv()

app = flask(__name__)

client = MongoClient(os.environ["MONGO_URI"])
collection = client["demo_db"]["people"]


@app.route("/", methods = ["GET", "POST"])

def form():
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        age = request.form.get("age", "").strip()

        if not name or not age.isdigit():
            error = "Name is required and age must be number"
        else:
            try:
                collection.insert_one({"name": name, "age": int(age)})
                return redirect(url_for("success"))
            except PyMongoError as e:
                error = f"Database error: {e}"

    return render_template("form.html", error=error)

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)