#librerias cotorras de mongo para que esto funcione y no se desarme jejejeje xd
from pymongo import MongoClient
#las claves jeje, desde aqui guardamos todo en la base de datos de mongodb atlas
client = MongoClient("mongodb+srv://a24308051280837_db_user:09OHjqHx7syYJbXX@cluster0.gvs8av6.mongodb.net/?appName=Cluster0")
#nombre de la base de datos
db = client["urn_sistema"]
