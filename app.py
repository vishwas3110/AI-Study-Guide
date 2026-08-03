import os

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from utils import extract_text, generate_study_guide

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    # Check if a file was selected
    if "pdf" not in request.files:
        return "No file selected."

    pdf = request.files["pdf"]

    if pdf.filename == "":
        return "Please choose a PDF."

    # Secure the filename
    filename = secure_filename(pdf.filename)

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    pdf.save(filepath)

    # Extract text from PDF
    notes = extract_text(filepath)

    # Generate study guide using Gemini
    guide = generate_study_guide(notes)

    return render_template(
        "result.html",
        guide=guide,
        filename=filename
    )


if __name__ == "__main__":
    app.run(debug=True)