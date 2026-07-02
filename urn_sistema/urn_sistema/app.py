#desde este archivo se inicia todo
#PAAARA QUE ES FLASK? En pocas palabras es para que se ejecute y se hostee en una IP local jsjsjsjasjjsajsa 
from flask import Flask
from routes.index import index_bp
from routes.alumnos import alumnos_bp
from routes.materias import materias_bp
from routes.inscripciones import inscripciones_bp
#le decimos al python que nuestra app se llama __name__ 
app = Flask(__name__)
#Obtenemos los documentos
app.register_blueprint(index_bp)
app.register_blueprint(alumnos_bp)
app.register_blueprint(materias_bp)
app.register_blueprint(inscripciones_bp)
#con esto literalmente se ejecuta el programa, si se borra no se ejecuta 
#basicamente aca le decimos que nuestra app se ejecute, no encuentro una buena manera de explicarlo, pero si la app es igual que main entonces si se puede ejecutar 
if __name__ == "__main__":
#ESTO NO SE USA SI NO ESTAMOS USANDO FLASK, EN ESTE CASO SI SE DEBE DE USAR 
    app.run(debug=True)
