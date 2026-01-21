from app import app
from db import db
from db.models import User

with app.app_context():
    users = [
        User(username='shaunak', api_key='key_shaunak_123'),
        User(username='anand', api_key='key_user2_456'),
        User(username='user3', api_key='key_user3_789'),
    ]
    db.session.bulk_save_objects(users)
    db.session.commit()
    print("✅ Users inserted successfully.")
