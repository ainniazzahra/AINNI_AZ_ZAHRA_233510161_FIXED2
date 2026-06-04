from models import db
from datetime import datetime

class SkinCondition(db.Model):
    __tablename__ = 'skin_conditions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    condition_date = db.Column(db.Date, nullable=False)
    moisture_level = db.Column(db.Integer, nullable=False)
    oiliness_level = db.Column(db.Integer, nullable=False)
    skin_issues = db.Column(db.String(255), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<SkinCondition {self.id} - {self.condition_date}>'
