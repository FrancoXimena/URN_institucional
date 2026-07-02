from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from bson.objectid import ObjectId

inscripciones_bp = Blueprint("inscripciones", __name__)
col = db["inscripciones"]

@inscripciones_bp.route("/inscripciones")
def ver_inscripciones():
    lista_inscripciones = list(col.find())
    return render_template("inscripciones.html", inscripciones=lista_inscripciones)

@inscripciones_bp.route("/inscripciones/nueva")
def nueva_inscripcion():
    return render_template("form_inscripcion.html", inscripcion=None)

@inscripciones_bp.route("/inscripciones/guardar", methods=["POST"])
def guardar_inscripcion():
    inscripcion = {
        "alumno": request.form["alumno"],
        "matricula": request.form["matricula"],
        "materia": request.form["materia"],
        "grupo": request.form["grupo"],
        "periodo": request.form["periodo"],
        "fecha_inscripcion": request.form["fecha_inscripcion"]
    }
    col.insert_one(inscripcion)
    return redirect(url_for("inscripciones.ver_inscripciones"))

@inscripciones_bp.route("/inscripciones/editar/<id>")
def editar_inscripcion(id):
    inscripcion = col.find_one({"_id": ObjectId(id)})
    return render_template("form_inscripcion.html", inscripcion=inscripcion)

@inscripciones_bp.route("/inscripciones/actualizar/<id>", methods=["POST"])
def actualizar_inscripcion(id):
    col.update_one({"_id": ObjectId(id)}, {"$set": {
        "alumno": request.form["alumno"],
        "matricula": request.form["matricula"],
        "materia": request.form["materia"],
        "grupo": request.form["grupo"],
        "periodo": request.form["periodo"],
        "fecha_inscripcion": request.form["fecha_inscripcion"]
    }})
    return redirect(url_for("inscripciones.ver_inscripciones"))

@inscripciones_bp.route("/inscripciones/eliminar/<id>")
def eliminar_inscripcion(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("inscripciones.ver_inscripciones"))
