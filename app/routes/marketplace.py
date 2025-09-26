from flask import Blueprint, render_template, jsonify
from flask_login import login_required, current_user
from app.models import Product, MarketInsight

marketplace_bp = Blueprint('marketplace', __name__)

@marketplace_bp.route('/')
@login_required
def marketplace():
    products = Product.query.limit(10).all()
    return render_template('marketplace/products.html', products=products)

@marketplace_bp.route('/product/<int:product_id>')
@login_required
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('marketplace/product_detail.html', product=product)

@marketplace_bp.route('/api/products')
@login_required
def api_products():
    products = Product.query.all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'price': p.price,
        'category': p.category,
        'region': p.region
    } for p in products])