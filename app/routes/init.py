from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    db.init_app(app)
    
    # Une route simple pour tester
    @app.route('/')
    def index():
        return '''
        <h1>🌱 AgriTech Marketplace - C'EST ACTIF !</h1>
        <p>Félicitations ! Votre application fonctionne.</p>
        <a href="/dashboard">Aller au tableau de bord</a>
        '''
    
    @app.route('/dashboard')
    def dashboard():
        return '<h2>Tableau de Bord</h2><p>Cette partie fonctionne aussi !</p>'
    
    return app