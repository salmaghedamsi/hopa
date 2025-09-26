from flask import Blueprint, render_template
from flask_login import login_required

products_bp = Blueprint('products', __name__)

@products_bp.route('/')
def products():
    return render_template('products/list.html')