from flask import Flask, render_template, request, jsonify
from datetime import datetime
from supabase import create_client

app = Flask(__name__)

# SUPABASE CONNECTION
url = "YOUR_SUPABASE_URL"
key = "YOUR_SUPABASE_KEY"

supabase = create_client(url, key)

students = {
"158001130056":"Prince William",
"104572140007":"Vonne Marcelah L. Dela Peña",
"104591130063":"Ashley Nicole M. Tolentino",
"107014130389":"Ciannarey Elsane C. Labandelo",
"104572130101":"Justine Angelo D. Carpio",
"104591130043":"Charlie Nicole Isuan"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scan", methods=["POST"])
def scan():

    lrn = request.json["lrn"]

    if lrn in students:

        now = datetime.now()

        data = {
            "lrn": lrn,
            "name": students[lrn],
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "status": "Present"
        }

        supabase.table("attendance").insert(data).execute()

        return jsonify({"message":"Attendance Recorded"})

    return jsonify({"message":"LRN Not Found"})


if __name__ == "__main__":
    app.run()