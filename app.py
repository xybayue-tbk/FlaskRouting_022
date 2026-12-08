from flask import Flask, Response, abort, render_template, request, send_from_directory

app = Flask(__name__, template_folder=".")


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/style.css")
def style():
    return send_from_directory(app.root_path, "style.css", mimetype="text/css")



