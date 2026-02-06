from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
import os

app = Flask(__name__)
app.secret_key = "secret123"

BASE_DIR = Path("files")
BASE_DIR.mkdir(exist_ok=True)

def list_files():
    return [p.name for p in BASE_DIR.iterdir() if p.is_file()]

@app.route("/")
def index():
    return render_template("index.html", files=list_files(), filedata="")

@app.route("/create", methods=["POST"])
def create():
    filename = request.form["filename"]
    content = request.form["content"]

    p = BASE_DIR / filename

    if not p.exists():
        p.write_text(content)
        flash("File created successfully!")
    else:
        flash("File already exists!")

    return redirect(url_for("index"))

@app.route("/read", methods=["POST"])
def read():
    filename = request.form["filename"]
    p = BASE_DIR / filename

    if p.exists():
        data = p.read_text()
        return render_template("index.html", files=list_files(), filedata=data)
    else:
        flash("File not found!")
        return redirect(url_for("index"))

@app.route("/update", methods=["POST"])
def update():
    filename = request.form["filename"]
    action = request.form["action"]
    content = request.form["content"]
    newname = request.form["newname"]

    p = BASE_DIR / filename

    if not p.exists():
        flash("File not found!")
        return redirect(url_for("index"))

    if action == "overwrite":
        p.write_text(content)
        flash("File overwritten successfully!")

    elif action == "append":
        with open(p, "a") as f:
            f.write(" " + content)
        flash("Content appended successfully!")

    elif action == "rename":
        if newname:
            p.rename(BASE_DIR / newname)
            flash("File renamed successfully!")
        else:
            flash("New filename required!")

    return redirect(url_for("index"))

@app.route("/delete", methods=["POST"])
def delete():
    filename = request.form["filename"]
    p = BASE_DIR / filename

    if p.exists():
        os.remove(p)
        flash("File deleted successfully!")
    else:
        flash("File not found!")

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
