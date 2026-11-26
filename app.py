from flask import Flask, render_template

app = Flask(__name__)

TRACKS = [
    {"id": 1, "name": "TESTTEST", "district": "Reinickendorf",
     "owner": "SC Beispiel e.V.", "price_per_hour": 40},
    {"id": 2, "name": "Stadion Mitte", "district": "Mitte",
     "owner": "LG Muster e.V.", "price_per_hour": 55},
    {"id": 3, "name": "Leichtathletikanlage Süd", "district": "Tempelhof",
     "owner": "TSV Test e.V.", "price_per_hour": 35},
]

@app.route("/")
def home():
    return render_template("tracks.html", tracks=TRACKS)