from flask import Flask, Response, abort, render_template, request, send_from_directory

app = Flask(__name__, template_folder=".")


@app.get("/")
def index():
    return render_template("index.html")



