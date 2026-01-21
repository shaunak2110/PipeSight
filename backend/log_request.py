from db.models import RequestLog, User
from db import db
from flask import request

def log_to_db(username, image_filename, object_count, result_image):
    user = User.query.filter_by(username=username).first()
    if not user:
        print(f"[WARN] User '{username}' not found.")
        return

    log = RequestLog(
        user_id=user.id,
        image_filename=image_filename,
        object_count=object_count,
        result_image=result_image
    )
    db.session.add(log)
    db.session.commit()
    print(f"[INFO] Request logged to DB for user: {username}")
