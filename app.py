from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contacto")
def contacto():
    return render_template("contacto.html")

@app.route("/productos")
def productos():
    return render_template("productos.html")

@app.route("/cotizacion")
def cotizacion():
    return render_template("cotizacion.html")

app.run(  )