from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db
from models.skincare_log import SkincareLog
from models.skincare_product import SkincareProduct
from datetime import date

logs_bp = Blueprint('logs', __name__, url_prefix='/logs')

@logs_bp.route('/')
@login_required
def index():
    logs = (
        SkincareLog.query
        .filter_by(user_id=current_user.id)
        .order_by(SkincareLog.usage_date.desc(), SkincareLog.created_at.desc())
        .all()
    )
    return render_template('logs/index.html', logs=logs)

@logs_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    products = SkincareProduct.query.filter_by(user_id=current_user.id).all()

    if request.method == 'POST':
        product_id = request.form.get('product_id')
        usage_date_str = request.form.get('usage_date', '')
        time_of_day = request.form.get('time_of_day', '')
        notes = request.form.get('notes', '').strip()

        if not product_id or not usage_date_str or not time_of_day:
            flash('Produk, tanggal, dan waktu pemakaian wajib diisi.', 'danger')
            return render_template('logs/form.html', action='Tambah', log=None, products=products)

        product = SkincareProduct.query.filter_by(id=product_id, user_id=current_user.id).first()
        if not product:
            flash('Produk tidak valid.', 'danger')
            return render_template('logs/form.html', action='Tambah', log=None, products=products)

        usage_date = date.fromisoformat(usage_date_str)
        log = SkincareLog(
            user_id=current_user.id,
            product_id=int(product_id),
            usage_date=usage_date,
            time_of_day=time_of_day,
            notes=notes
        )
        db.session.add(log)
        db.session.commit()
        flash('Catatan pemakaian berhasil ditambahkan!', 'success')
        return redirect(url_for('logs.index'))

    return render_template('logs/form.html', action='Tambah', log=None, products=products)

@logs_bp.route('/edit/<int:log_id>', methods=['GET', 'POST'])
@login_required
def edit(log_id):
    log = SkincareLog.query.filter_by(id=log_id, user_id=current_user.id).first_or_404()
    products = SkincareProduct.query.filter_by(user_id=current_user.id).all()

    if request.method == 'POST':
        product_id = request.form.get('product_id')
        usage_date_str = request.form.get('usage_date', '')
        time_of_day = request.form.get('time_of_day', '')
        notes = request.form.get('notes', '').strip()

        if not product_id or not usage_date_str or not time_of_day:
            flash('Produk, tanggal, dan waktu pemakaian wajib diisi.', 'danger')
            return render_template('logs/form.html', action='Edit', log=log, products=products)

        product = SkincareProduct.query.filter_by(id=product_id, user_id=current_user.id).first()
        if not product:
            flash('Produk tidak valid.', 'danger')
            return render_template('logs/form.html', action='Edit', log=log, products=products)

        log.product_id = int(product_id)
        log.usage_date = date.fromisoformat(usage_date_str)
        log.time_of_day = time_of_day
        log.notes = notes
        db.session.commit()
        flash('Catatan pemakaian berhasil diperbarui!', 'success')
        return redirect(url_for('logs.index'))

    return render_template('logs/form.html', action='Edit', log=log, products=products)

@logs_bp.route('/delete/<int:log_id>', methods=['POST'])
@login_required
def delete(log_id):
    log = SkincareLog.query.filter_by(id=log_id, user_id=current_user.id).first_or_404()
    db.session.delete(log)
    db.session.commit()
    flash('Catatan pemakaian berhasil dihapus.', 'info')
    return redirect(url_for('logs.index'))
