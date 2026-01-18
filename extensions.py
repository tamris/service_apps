from flask_pymongo import PyMongo
from flask_jwt_extended import JWTManager

# Inisialisasi tanpa 'app' dulu
mongo = PyMongo()
jwt = JWTManager()