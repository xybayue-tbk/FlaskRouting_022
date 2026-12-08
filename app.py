from flask import Flask, Response, abort, render_template, request, send_from_directory

app = Flask(__name__, template_folder=".")


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/style.css")
def style():
    return send_from_directory(app.root_path, "style.css", mimetype="text/css")


@app.post("/login")
def login():
    name = request.form.get("nm", "").strip()
    if not name:
        abort(400, description="Nama tidak boleh kosong.")

    return Response(
        f"Halo, {name}! Anda berhasil mengirim nama.",
        mimetype="text/plain",
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
