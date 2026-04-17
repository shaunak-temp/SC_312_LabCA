from fastapi import HTTPException
from database import users_db
from security import hash_password, verify_password
from logger import log_event
import uuid

sessions = {}

def register_user(email, password, role):
    if email in users_db:
        raise HTTPException(status_code=400, detail="User exists")

    users_db[email] = {
        "password": hash_password(password),
        "role": role
    }

    log_event(f"User registered: {email}")

def login_user(email, password):
    if email not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(password, users_db[email]["password"]):
        log_event(f"Failed login attempt: {email}")
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = str(uuid.uuid4())
    sessions[token] = email

    log_event(f"User logged in: {email}")

    return {"token": token}

def get_user_from_token(token):
    if token not in sessions:
        raise HTTPException(status_code=401, detail="Invalid session")

    return sessions[token]