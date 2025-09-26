from . import db
from flask_login import UserMixin
from datetime import datetime

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    user_type = db.Column(db.String(20), default='farmer')  # farmer, buyer, investor
    region = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    products = db.relationship('Product', backref='farmer', lazy=True)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    unit = db.Column(db.String(20), default='kg')
    farmer_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    region = db.Column(db.String(100), nullable=False)
    image_url = db.Column(db.String(200))
    is_organic = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class MarketInsight(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    crop_type = db.Column(db.String(50), nullable=False)
    region = db.Column(db.String(100), nullable=False)
    average_price = db.Column(db.Float)
    demand_score = db.Column(db.Float)
    sales_volume = db.Column(db.Integer)
    trending_score = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)