from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db
from models.skin_condition import SkinCondition
from datetime import date

conditions_bp = Blueprint('conditions', __name__, url_prefix='/conditions')

@conditions_bp.route('/')
@login_required
def index():
    conditions = (
        SkinCondition.query
        .filter_by(user_id=current_user.id)
        .order_by(SkinCondition.condition_date.desc(), SkinCondition.created_at.desc())
        .all()
    )
    return render_template('conditions/index.html', conditions=conditions)

@conditions_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        condition_date_str = request.form.get('condition_date', '')
        moisture_level = request.form.get('moisture_level', '')
        oiliness_level = request.form.get('oiliness_level', '')
        skin_issues = request.form.get('skin_issues', '').strip()
        notes = request.form.get('notes', '').strip()

        if not condition_date_str or not moisture_level or not oiliness_level:
            flash('Tanggal, moisture level, dan oiliness level wajib diisi.', 'danger')
            return render_template('conditions/form.html', action='Tambah', condition=None)

        moisture_level = int(moisture_level)
        oiliness_level = int(oiliness_level)

        if not (1 <= moisture_level <= 10) or not (1 <= oiliness_level <= 10):
            flash('Level harus antara 1 sampai 10.', 'danger')
            return render_template('conditions/form.html', action='Tambah', condition=None)

        condition = SkinCondition(
            user_id=current_user.id,
            condition_date=date.fromisoformat(condition_date_str),
            moisture_level=moisture_level,
            oiliness_level=oiliness_level,
            skin_issues=skin_issues,
            notes=notes
        )
        db.session.add(condition)
        db.session.commit()
        flash('Kondisi kulit berhasil dicatat!', 'success')
        return redirect(url_for('conditions.index'))

    return render_template('conditions/form.html', action='Tambah', condition=None)

@conditions_bp.route('/edit/<int:condition_id>', methods=['GET', 'POST'])
@login_required
def edit(condition_id):
    condition = SkinCondition.query.filter_by(id=condition_id, user_id=current_user.id).first_or_404()

    if request.method == 'POST':
        condition_date_str = request.form.get('condition_date', '')
        moisture_level = request.form.get('moisture_level', '')
        oiliness_level = request.form.get('oiliness_level', '')
        skin_issues = request.form.get('skin_issues', '').strip()
        notes = request.form.get('notes', '').strip()

        if not condition_date_str or not moisture_level or not oiliness_level:
            flash('Tanggal, moisture level, dan oiliness level wajib diisi.', 'danger')
            return render_template('conditions/form.html', action='Edit', condition=condition)

        moisture_level = int(moisture_level)
        oiliness_level = int(oiliness_level)

        if not (1 <= moisture_level <= 10) or not (1 <= oiliness_level <= 10):
            flash('Level harus antara 1 sampai 10.', 'danger')
            return render_template('conditions/form.html', action='Edit', condition=condition)

        condition.condition_date = date.fromisoformat(condition_date_str)
        condition.moisture_level = moisture_level
        condition.oiliness_level = oiliness_level
        condition.skin_issues = skin_issues
        condition.notes = notes
        db.session.commit()
        flash('Kondisi kulit berhasil diperbarui!', 'success')
        return redirect(url_for('conditions.index'))

    return render_template('conditions/form.html', action='Edit', condition=condition)

@conditions_bp.route('/delete/<int:condition_id>', methods=['POST'])
@login_required
def delete(condition_id):
    condition = SkinCondition.query.filter_by(id=condition_id, user_id=current_user.id).first_or_404()
    db.session.delete(condition)
    db.session.commit()
    flash('Catatan kondisi kulit berhasil dihapus.', 'info')
    return redirect(url_for('conditions.index'))
