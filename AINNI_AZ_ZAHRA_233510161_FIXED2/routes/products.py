from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db
from models.skincare_product import SkincareProduct
from models.skincare_log import SkincareLog

products_bp = Blueprint('products', __name__, url_prefix='/products')

@products_bp.route('/')
@login_required
def index():
    products = SkincareProduct.query.filter_by(user_id=current_user.id).order_by(SkincareProduct.created_at.desc()).all()
    return render_template('products/index.html', products=products)

@products_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        product_name = request.form.get('product_name', '').strip()
        brand = request.form.get('brand', '').strip()
        product_type = request.form.get('product_type', '').strip()
        description = request.form.get('description', '').strip()

        if not product_name or not brand or not product_type:
            flash('Nama produk, brand, dan tipe produk wajib diisi.', 'danger')
            return render_template('products/form.html', action='Tambah', product=None)

        product = SkincareProduct(
            user_id=current_user.id,
            product_name=product_name,
            brand=brand,
            product_type=product_type,
            description=description
        )
        db.session.add(product)
        db.session.commit()
        flash('Produk berhasil ditambahkan!', 'success')
        return redirect(url_for('products.index'))

    return render_template('products/form.html', action='Tambah', product=None)

@products_bp.route('/edit/<int:product_id>', methods=['GET', 'POST'])
@login_required
def edit(product_id):
    product = SkincareProduct.query.filter_by(id=product_id, user_id=current_user.id).first_or_404()

    if request.method == 'POST':
        product_name = request.form.get('product_name', '').strip()
        brand = request.form.get('brand', '').strip()
        product_type = request.form.get('product_type', '').strip()
        description = request.form.get('description', '').strip()

        if not product_name or not brand or not product_type:
            flash('Nama produk, brand, dan tipe produk wajib diisi.', 'danger')
            return render_template('products/form.html', action='Edit', product=product)

        product.product_name = product_name
        product.brand = brand
        product.product_type = product_type
        product.description = description
        db.session.commit()
        flash('Produk berhasil diperbarui!', 'success')
        return redirect(url_for('products.index'))

    return render_template('products/form.html', action='Edit', product=product)

@products_bp.route('/delete/<int:product_id>', methods=['POST'])
@login_required
def delete(product_id):
    product = SkincareProduct.query.filter_by(id=product_id, user_id=current_user.id).first_or_404()
    db.session.delete(product)
    db.session.commit()
    flash('Produk berhasil dihapus.', 'info')
    return redirect(url_for('products.index'))
