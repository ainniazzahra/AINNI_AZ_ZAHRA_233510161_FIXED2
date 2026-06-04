from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from models.skincare_log import SkincareLog
from models.skin_condition import SkinCondition
from datetime import date

history_bp = Blueprint('history', __name__, url_prefix='/history')

@history_bp.route('/')
@login_required
def index():
    date_from_str = request.args.get('date_from', '')
    date_to_str = request.args.get('date_to', '')

    logs_query = SkincareLog.query.filter_by(user_id=current_user.id)
    conditions_query = SkinCondition.query.filter_by(user_id=current_user.id)

    if date_from_str:
        try:
            date_from = date.fromisoformat(date_from_str)
            logs_query = logs_query.filter(SkincareLog.usage_date >= date_from)
            conditions_query = conditions_query.filter(SkinCondition.condition_date >= date_from)
        except ValueError:
            pass

    if date_to_str:
        try:
            date_to = date.fromisoformat(date_to_str)
            logs_query = logs_query.filter(SkincareLog.usage_date <= date_to)
            conditions_query = conditions_query.filter(SkinCondition.condition_date <= date_to)
        except ValueError:
            pass

    logs = logs_query.order_by(SkincareLog.usage_date.desc()).all()
    conditions = conditions_query.order_by(SkinCondition.condition_date.desc()).all()

    return render_template(
        'history/index.html',
        logs=logs,
        conditions=conditions,
        date_from=date_from_str,
        date_to=date_to_str
    )
