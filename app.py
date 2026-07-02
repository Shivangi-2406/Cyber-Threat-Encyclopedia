from flask import Flask, render_template
import json

app = Flask(__name__)

with open("threats.json", "r", encoding="utf-8") as file:
    threats = json.load(file)

@app.route("/")
def home():
    return render_template(
        "index.html",
        threats=threats,
        total=len(threats)
    )

if __name__ == "__main__":
    app.run(debug=True)