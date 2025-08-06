from app.db import db

class MathRequest(db.Model):
    __tablename__ = 'math_requests'

    id = db.Column(db.Integer, primary_key=True)
    operation = db.Column(db.String(50), nullable=False)
    input_data = db.Column(db.String(200), nullable=False)
    result = db.Column(db.String(100), nullable=False)
