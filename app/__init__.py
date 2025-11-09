from flask import Flask
from config import Config
from app.models import db
from flask_migrate import Migrate

migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Registrar blueprints (rutas)
    from app.routes import main_bp
    app.register_blueprint(main_bp)
    
    return app