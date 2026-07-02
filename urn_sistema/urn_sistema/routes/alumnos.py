from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

alumnos_bp = Blueprint("alumnos", __name__)
col = db["alumnos"]

@alumnos_bp.route("/alumnos")
def ver_alumnos():
    lista_alumnos = list(col.find())
    return render_template("alumnos.html", alumnos=lista_alumnos)

@alumnos_bp.route("/alumnos/nuevo")
def nuevo_alumno():
    return render_template("form_alumno.html", alumno=None)
#obtenemos los datos para guardarlos(en la mayoria de bloques de codigo como este tipo con el metodo CRUD hacemos esto)
@alumnos_bp.route("/alumnos/guardar", methods=["POST"])
def guardar_alumno():
    alumno = {
        "matricula": request.form["matricula"],
        "nombre": request.form["nombre"],
        "apellido": request.form["apellido"],
        "carrera": request.form["carrera"],
        "semestre": request.form["semestre"],
        "email": request.form["email"]
    }
    col.insert_one(alumno)
    return redirect(url_for("alumnos.ver_alumnos"))

@alumnos_bp.route("/alumnos/editar/<id>")
def editar_alumno(id):
    alumno = col.find_one({"_id": ObjectId(id)})
    return render_template("form_alumno.html", alumno=alumno)

@alumnos_bp.route("/alumnos/actualizar/<id>", methods=["POST"])
def actualizar_alumno(id):
    col.update_one({"_id": ObjectId(id)}, {"$set": {
        "matricula": request.form["matricula"],
        "nombre": request.form["nombre"],
        "apellido": request.form["apellido"],
        "carrera": request.form["carrera"],
        "semestre": request.form["semestre"],
        "email": request.form["email"]
    }})
    return redirect(url_for("alumnos.ver_alumnos"))

@alumnos_bp.route("/alumnos/eliminar/<id>")
def eliminar_alumno(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("alumnos.ver_alumnos"))
