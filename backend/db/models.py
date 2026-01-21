from . import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    api_key = db.Column(db.String(255), unique=True, nullable=False)

class RequestLog(db.Model):
    __tablename__ = 'request_logs'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    request_time = db.Column(db.DateTime, default=datetime.utcnow)
    image_filename = db.Column(db.String(255), nullable=False)
    object_count = db.Column(db.Integer, nullable=False)
    result_image = db.Column(db.String(255), nullable=False)

    user = db.relationship('User', backref=db.backref('logs', lazy=True))
