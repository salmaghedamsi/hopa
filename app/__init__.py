from flask import Flask, render_template, redirect, url_for, flash, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from datetime import datetime
import hashlib

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    
    # ================= CONFIGURATION =================
    app.config['SECRET_KEY'] = 'agri-tech-secret-key-2024'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///agri_tech.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # ================= INITIALISATION EXTENSIONS =================
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message_category = 'info'
    
    # ================= FONCTIONS UTILITAIRES =================
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    # ================= IMPORT DES MODÈLES =================
    from app.models import User, Product, MarketInsight
    
    # ================= CONFIGURATION FLASK-LOGIN =================
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # ================= ROUTES D'AUTHENTIFICATION =================
    
    @app.route('/')
    def index():
        """Page d'accueil"""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        return render_template('index.html')
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """Page de connexion"""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        
        if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            remember = bool(request.form.get('remember'))
            
            user = User.query.filter_by(username=username).first()
            
            if user and user.password_hash == hash_password(password):
                login_user(user, remember=remember)
                flash('Connexion réussie! Bienvenue sur AgriTech Marketplace.', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Nom d\'utilisateur ou mot de passe incorrect.', 'error')
        
        return render_template('auth/login.html')
    
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        """Page d'inscription"""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
            
        if request.method == 'POST':
            username = request.form.get('username')
            email = request.form.get('email')
            password = request.form.get('password')
            user_type = request.form.get('user_type', 'farmer')
            region = request.form.get('region', '')
            
            # Validation
            if User.query.filter_by(username=username).first():
                flash('Ce nom d\'utilisateur existe déjà.', 'error')
                return render_template('auth/register.html')
            
            if User.query.filter_by(email=email).first():
                flash('Cet email est déjà utilisé.', 'error')
                return render_template('auth/register.html')
            
            # Création de l'utilisateur
            new_user = User(
                username=username,
                email=email,
                password_hash=hash_password(password),
                user_type=user_type,
                region=region
            )
            
            db.session.add(new_user)
            db.session.commit()
            
            flash('Compte créé avec succès! Vous pouvez maintenant vous connecter.', 'success')
            return redirect(url_for('login'))
        
        return render_template('auth/register.html')
    
    @app.route('/logout')
    @login_required
    def logout():
        """Déconnexion"""
        logout_user()
        flash('Vous avez été déconnecté avec succès.', 'success')
        return redirect(url_for('index'))
    
    # ================= ROUTES PRINCIPALES (après authentification) =================
    
    @app.route('/dashboard')
    @login_required
    def dashboard():
        """Tableau de bord principal"""
        # Statistiques simulées
        stats = {
            'products_count': 12,
            'revenue': 2540,
            'sales_count': 48,
            'rating': 4.7
        }
        
        return render_template('marketplace/dashboard.html', 
                             user=current_user, 
                             stats=stats)
    
    @app.route('/market')
    @login_required
    def market():
        """Page des market insights"""
        # Données simulées pour les insights
        insights = [
            {
                'crop_type': 'Tomates',
                'average_price': 2.5,
                'demand_score': 85,
                'trending_score': 92,
                'region': 'Sfax'
            },
            {
                'crop_type': 'Blé dur',
                'average_price': 1.8,
                'demand_score': 70,
                'trending_score': 78,
                'region': 'Béja'
            },
            {
                'crop_type': 'Dattes',
                'average_price': 15.0,
                'demand_score': 90,
                'trending_score': 95,
                'region': 'Tozeur'
            }
        ]
        
        return render_template('insights/market_insights.html', 
                             insights=insights,
                             now=datetime.utcnow())
    
    @app.route('/trending')
    @login_required
    def trending():
        """Page des cultures tendances"""
        trending_data = [
            {'crop': 'Tomates', 'price': 2.5, 'demand': 'high', 'trend': 'up', 'growth': '+15%'},
            {'crop': 'Blé dur', 'price': 1.8, 'demand': 'medium', 'trend': 'stable', 'growth': '+5%'},
            {'crop': 'Dattes', 'price': 15.0, 'demand': 'high', 'trend': 'up', 'growth': '+12%'},
            {'crop': 'Olives', 'price': 8.5, 'demand': 'medium', 'trend': 'up', 'growth': '+8%'},
            {'crop': 'Agrumes', 'price': 3.2, 'demand': 'high', 'trend': 'stable', 'growth': '+3%'}
        ]
        
        return render_template('insights/trending_crops.html', 
                             trending_data=trending_data)
    
    @app.route('/products')
    @login_required
    def products():
        """Page des produits/marketplace"""
        # Produits simulés
        products_data = [
            {
                'id': 1,
                'name': 'Tomates Bio',
                'price': 2.5,
                'category': 'Légumes',
                'quantity': 100,
                'unit': 'kg',
                'region': 'Sfax',
                'farmer': 'Ahmed Ben Salah',
                'is_organic': True
            },
            {
                'id': 2,
                'name': 'Blé Dur Premium',
                'price': 1.8,
                'category': 'Céréales',
                'quantity': 500,
                'unit': 'kg',
                'region': 'Béja',
                'farmer': 'Mohamed Trad',
                'is_organic': False
            },
            {
                'id': 3,
                'name': 'Dattes Deglet Nour',
                'price': 15.0,
                'category': 'Fruits',
                'quantity': 50,
                'unit': 'kg',
                'region': 'Tozeur',
                'farmer': 'Fatima Zohra',
                'is_organic': True
            }
        ]
        
        return render_template('marketplace/products.html', 
                             products=products_data)
    
    @app.route('/product/<int:product_id>')
    @login_required
    def product_detail(product_id):
        """Détail d'un produit"""
        # Simulation de données produit
        product = {
            'id': product_id,
            'name': 'Tomates Bio',
            'price': 2.5,
            'description': 'Tomates biologiques cultivées naturellement sans pesticides. Récoltées quotidiennement pour une fraîcheur optimale.',
            'category': 'Légumes',
            'quantity': 100,
            'unit': 'kg',
            'region': 'Sfax',
            'farmer': 'Ahmed Ben Salah',
            'is_organic': True,
            'certification': 'Bio Tunisie',
            'harvest_date': '2024-01-15'
        }
        
        return render_template('marketplace/product_detail.html', 
                             product=product)
    
    # ================= API ENDPOINTS =================
    
    @app.route('/api/trending')
    @login_required
    def api_trending():
        """API pour les données tendances"""
        trending_data = [
            {
                'crop_type': 'Tomates',
                'average_price': 2.5,
                'demand_score': 85,
                'trending_score': 92,
                'region': 'Sfax',
                'growth': '+15%'
            },
            {
                'crop_type': 'Dattes',
                'average_price': 15.0,
                'demand_score': 90,
                'trending_score': 95,
                'region': 'Tozeur',
                'growth': '+12%'
            }
        ]
        
        return jsonify(trending_data)
    
    @app.route('/api/products')
    @login_required
    def api_products():
        """API pour les produits"""
        products_data = [
            {
                'id': 1,
                'name': 'Tomates Bio',
                'price': 2.5,
                'category': 'Légumes',
                'region': 'Sfax'
            },
            {
                'id': 2,
                'name': 'Blé Dur',
                'price': 1.8,
                'category': 'Céréales',
                'region': 'Béja'
            }
        ]
        
        return jsonify(products_data)
    
    # ================= GESTION D'ERREURS =================
    
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500
    
    # ================= CONTEXT PROCESSORS =================
    
    @app.context_processor
    def inject_now():
        """Injecte la date actuelle dans tous les templates"""
        return {'now': datetime.utcnow()}
    
    @app.context_processor
    def inject_user_stats():
        """Injecte des statistiques utilisateur dans les templates"""
        if current_user.is_authenticated:
            return {
                'user_products_count': 12,
                'user_revenue': 2540
            }
        return {}
    
    # ================= INITIALISATION BASE DE DONNÉES =================
    
    with app.app_context():
        # Créer les tables
        db.create_all()
        
        # Créer des utilisateurs de test si la base est vide
        if not User.query.first():
            print("👥 Création des utilisateurs de test...")
            
            users = [
                User(
                    username='farmer1',
                    email='farmer@agritech.tn',
                    password_hash=hash_password('farmer123'),
                    user_type='farmer',
                    region='Sfax'
                ),
                User(
                    username='buyer1',
                    email='buyer@agritech.tn',
                    password_hash=hash_password('buyer123'),
                    user_type='buyer',
                    region='Tunis'
                ),
                User(
                    username='investor1',
                    email='investor@agritech.tn',
                    password_hash=hash_password('investor123'),
                    user_type='investor',
                    region='Sousse'
                )
            ]
            
            for user in users:
                db.session.add(user)
            
            db.session.commit()
            print("✅ Utilisateurs de test créés avec succès!")
            print("   👨‍🌾 farmer1 / farmer123")
            print("   🛒 buyer1 / buyer123")
            print("   💼 investor1 / investor123")
    
    return app