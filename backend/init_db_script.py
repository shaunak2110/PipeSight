from app import app  # Flask app with DB already initialized
from db import db

with app.app_context():
    db.create_all()
    print("✅ Tables created successfully.")
