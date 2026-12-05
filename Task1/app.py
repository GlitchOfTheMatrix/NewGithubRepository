from flask import jsonify, Flask as flask
from data import DemoData

app = flask(__name__)



@app.get("/api")
def home():
    return jsonify(DemoData)

if __name__ == "__main__":
    app.run(debug=True)