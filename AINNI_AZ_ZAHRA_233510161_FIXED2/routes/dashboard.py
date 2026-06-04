from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.skincare_product import SkincareProduct
from models.skincare_log import SkincareLog
from models.skin_condition import SkinCondition

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@dashboard_bp.route('/dashboard')
@login_required
def index():
    total_products = SkincareProduct.query.filter_by(user_id=current_user.id).count()
    total_logs = SkincareLog.query.filter_by(user_id=current_user.id).count()
    total_conditions = SkinCondition.query.filter_by(user_id=current_user.id).count()

    recent_logs = (
        SkincareLog.query
        .filter_by(user_id=current_user.id)
        .order_by(SkincareLog.created_at.desc())
        .limit(5)
        .all()
    )

    recent_conditions = (
        SkinCondition.query
        .filter_by(user_id=current_user.id)
        .order_by(SkinCondition.created_at.desc())
        .limit(5)
        .all()
    )

    recent_products = (
        SkincareProduct.query
        .filter_by(user_id=current_user.id)
        .order_by(SkincareProduct.created_at.desc())
        .limit(5)
        .all()
    )

    return render_template(
        'dashboard/index.html',
        total_products=total_products,
        total_logs=total_logs,
        total_conditions=total_conditions,
        recent_logs=recent_logs,
        recent_conditions=recent_conditions,
        recent_products=recent_products
    )
