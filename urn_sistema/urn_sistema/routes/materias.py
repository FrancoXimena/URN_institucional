from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

materias_bp = Blueprint("materias", __name__)
col = db["materias"]

@materias_bp.route("/materias")
def ver_materias():
    lista_materias = list(col.find())
    return render_template("materias.html", materias=lista_materias)

@materias_bp.route("/materias/nueva")
def nueva_materia():
    return render_template("form_materia.html", materia=None)

@materias_bp.route("/materias/guardar", methods=["POST"])
def guardar_materia():
    materia = {
        "clave": request.form["clave"],
        "nombre": request.form["nombre"],
        "creditos": request.form["creditos"],
        "docente": request.form["docente"],
        "horario": request.form["horario"],
        "aula": request.form["aula"]
    }
    col.insert_one(materia)
    return redirect(url_for("materias.ver_materias"))

@materias_bp.route("/materias/editar/<id>")
def editar_materia(id):
    materia = col.find_one({"_id": ObjectId(id)})
    return render_template("form_materia.html", materia=materia)

@materias_bp.route("/materias/actualizar/<id>", methods=["POST"])
def actualizar_materia(id):
    col.update_one({"_id": ObjectId(id)}, {"$set": {
        "clave": request.form["clave"],
        "nombre": request.form["nombre"],
        "creditos": request.form["creditos"],
        "docente": request.form["docente"],
        "horario": request.form["horario"],
        "aula": request.form["aula"]
    }})
    return redirect(url_for("materias.ver_materias"))

@materias_bp.route("/materias/eliminar/<id>")
def eliminar_materia(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("materias.ver_materias"))
