from flask import Flask, render_template, request
import pandas as pd
import os

ARCHIVO_EXCEL = "alumnos.xlsx"

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
@app .route("/cmatematicas")
def cmatematicas():
    return render_template("cmatematicas.html")

@app.route("/cmatematicas1.html")
def cmatematicas1():
    return render_template("cmatematicas1.html")

@app.route("/cmatematicas2.html")
def cmatematicas2():
    return render_template("cmatematicas2.html")

@app.route("/cmatematicas3.html")
def cmatematicas3():
    return render_template("cmatematicas3.html")


@app.route("/registro")
def formulario_registro():
    return render_template("registro.html")

@app.route("/glosario")
def glosario():
    return render_template("glosario.html")

@app.route("/registrar", methods=["POST"])
def registrar():
    NControl = request.form["Id"]
    nombre = request.form["nombre"]
    edad = request.form["edad"]
    correo = request.form["correo"]
    grupo = request.form["grupo"]

    nuevo_alumno = {
        "Id": NControl,
        "Nombre": nombre,
        "Edad": edad,
        "Correo": correo,
        "Grupo": grupo
    }

    archivo = "alumnos.xlsx"

    if os.path.exists(archivo):
        datos = pd.read_excel(archivo)

        datos = pd.concat(
            [datos, pd.DataFrame([nuevo_alumno])],
            ignore_index=True
        )
    else:
        datos = pd.DataFrame([nuevo_alumno])

    datos.to_excel(archivo, index=False)

    return render_template("registrado.html")

@app.route("/inicio")
def inicio():
    return render_template("inicio.html")

@app.route("/materias")
def materias():
    return render_template("materias.html")

@app.route("/matematicas")
def matematicas():
    return render_template("matematicas.html")

@app.route("/lengua")
def lengua():
    return render_template("lengua.html")

@app.route("/clengua")
def clengua():
    return render_template("clengua.html")


@app.route("/clengua1")
def clengua1():
    return render_template("clengua1.html")

@app.route("/clengua2")
def clengua2():
    return render_template("clengua2.html")

@app.route("/ciencias")
def ciencias():
    return render_template("ciencias.html")

@app.route("/cciencias")
def cciencias():
    return render_template("cciencias.html")


@app.route("/cciencias1")
def cciencias1():
    return render_template("cciencias1.html")

@app.route("/cciencias2")
def cciencias2():
    return render_template("cciencias2.html")

@app.route("/cciencias3")
def cciencias3():
    return render_template("cciencias3.html")

@app.route("/cciencias4")
def cciencias4():
    return render_template("cciencias4.html")

@app.route("/chumanidades")
def chumanidades():
    return render_template("chumanidades.html")

@app.route("/humanidades")
def humanidades():
    return render_template("humanidades.html")

@app.route("/chumanidades1")
def chumanidades1():
    return render_template("chumanidades1.html")

@app.route("/chumanidades2")
def chumanidades2():
    return render_template("chumanidades2.html")

@app.route("/chumanidades3")
def chumanidades3():
    return render_template("chumanidades3.html")

@app.route("/chumanidades4")
def chumanidades4():
    return render_template("chumanidades4.html")


@app.route("/cuestionarios")
def cuestionarios():
    return render_template("cuestionarios.html")

@app.route("/buscar", methods=["GET", "POST"])
def buscar():

    mensaje = ""
    informacion = None

    if request.method == "POST":

        dato = request.form["dato"]

        datos = pd.read_excel(ARCHIVO_EXCEL)

        resultado = datos[datos["Id"].astype(str) == dato]

        if not resultado.empty:
            return render_template("inicio.html")
        else:
            mensaje = "No se encontró ningún alumno con ese ID."

    return render_template("buscar.html", mensaje=mensaje, informacion=informacion)
if __name__ == "__main__":
    app.run(debug=True)