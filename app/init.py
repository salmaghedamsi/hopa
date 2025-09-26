from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import config

db = SQLAlchemy()
login_manager = LoginManager()

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialiser les extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'
    
    # Importer les modèles
    from app.models import User, Product, MarketInsight
    
    # Configurer le user_loader
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Enregistrer les blueprints
    from app.routes.auth import auth_bp
    from app.routes.main import main_bp
    from app.routes.marketplace import marketplace_bp
    from app.routes.market_insights import insights_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(marketplace_bp, url_prefix='/marketplace')
    app.register_blueprint(insights_bp, url_prefix='/insights')
    
    # Créer les tables
    with app.app_context():
        db.create_all()
    
    return app