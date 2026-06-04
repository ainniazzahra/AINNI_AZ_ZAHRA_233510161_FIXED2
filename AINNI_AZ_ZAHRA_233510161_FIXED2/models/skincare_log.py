from models import db
from datetime import datetime

class SkincareLog(db.Model):
    __tablename__ = 'skincare_logs'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('skincare_products.id'), nullable=False)
    usage_date = db.Column(db.Date, nullable=False)
    time_of_day = db.Column(db.String(20), nullable=False)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<SkincareLog {self.id} - {self.usage_date}>'
