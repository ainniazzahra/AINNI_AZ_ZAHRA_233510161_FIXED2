from models import db
from datetime import datetime

class SkincareProduct(db.Model):
    __tablename__ = 'skincare_products'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_name = db.Column(db.String(150), nullable=False)
    brand = db.Column(db.String(100), nullable=False)
    product_type = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    logs = db.relationship('SkincareLog', backref='product', lazy=True)

    def __repr__(self):
        return f'<SkincareProduct {self.product_name}>'
