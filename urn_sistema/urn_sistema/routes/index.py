from flask import Blueprint, render_template
from database import db

index_bp = Blueprint("index", __name__)

@index_bp.route("/")
def inicio():
    total_alumnos = db["alumnos"].count_documents({})
    total_materias = db["materias"].count_documents({})
    total_inscripciones = db["inscripciones"].count_documents({})
    return render_template("index.html", total_alumnos=total_alumnos, total_materias=total_materias, total_inscripciones=total_inscripciones)
