import os
from flask import Flask, request, render_template, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient(os.environ["MONGO_URI"])
collection = client["demo_db"]["todos"]


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/submittodoitem")
def submit_todo_item():
    name = request.form.get("itemName", "").strip()
    description = request.form.get("itemDescription", "").strip()

    if not name:
        return "Item name is required", 400

    collection.insert_one({"itemName": name, "itemDescription": description})
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)