from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from app.models import MarketInsight, Product
from datetime import datetime, timedelta

insights_bp = Blueprint('insights', __name__)

@insights_bp.route('/')
@login_required
def market_insights():
    insights = MarketInsight.query.order_by(MarketInsight.trending_score.desc()).limit(10).all()
    return render_template('insights/market_insights.html', insights=insights)

@insights_bp.route('/trending')
@login_required
def trending_crops():
    # Données simulées pour les cultures tendances
    trending_data = [
        {'crop': 'Tomates', 'price': 2.5, 'demand': 'high', 'trend': 'up'},
        {'crop': 'Blé dur', 'price': 1.8, 'demand': 'medium', 'trend': 'stable'},
        {'crop': 'Dattes', 'price': 15.0, 'demand': 'high', 'trend': 'up'},
        {'crop': 'Olives', 'price': 8.5, 'demand': 'medium', 'trend': 'up'},
        {'crop': 'Agrumes', 'price': 3.2, 'demand': 'high', 'trend': 'stable'}
    ]
    return render_template('insights/trending_crops.html', trending_data=trending_data)

@insights_bp.route('/api/trending')
@login_required
def api_trending():
    # API pour les données tendances (simulées)
    trending_data = [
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
        }
    ]
    return jsonify(trending_data)