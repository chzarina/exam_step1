# app/sessions.py
from uuid import uuid4

# Oddiy dictda sessionlar saqlanadi
sessions = {}

def create_session(name, email):
    session_id = str(uuid4())
    sessions[session_id] = {
        "name": name,
        "email": email
    }
    return session_id

def update_session(session_id, key, value):
    if session_id in sessions:
        sessions[session_id][key] = value
        return True
    return False

def get_session(session_id):
    return sessions.get(session_id)

def delete_session(session_id):
    if session_id in sessions:
        del sessions[session_id]
