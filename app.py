from flask import Flask
from config import Config
from flask_pymongo import PyMongo
from routes.web.dashboard import web_bp
from routes.web.galeri import galeri_bp
from routes.api.galeri import api_bp


app = Flask(__name__)
# app.secret_key = '12144424234'  # Tambahkan secret key untuk session flash

app.config.from_object(Config)
mongo = PyMongo(app)


# --- REGISTER BLUEPRINT ---
app.register_blueprint(web_bp)
app.register_blueprint(galeri_bp)


# 2. Register API (Mobile)
app.register_blueprint(api_bp, url_prefix='/api')

if __name__ == '__main__':
    app.run(debug=True)