# app.py
from flask import Flask
from config import Config
from extensions import mongo , jwt # Ambil dari extensions
from routes.web.dashboard import web_bp
from routes.web.galeri import galeri_bp
from routes.api.galeri_api import api_bp

app = Flask(__name__)
app.config.from_object(Config)

# 1. Inisialisasi Database
mongo.init_app(app)
jwt.init_app(app)

# 2. Register Blueprint
app.register_blueprint(web_bp)
app.register_blueprint(galeri_bp)

# 3. Register API Blueprint
app.register_blueprint(api_bp, url_prefix='/api')

if __name__ == '__main__':
    app.run(debug=True)