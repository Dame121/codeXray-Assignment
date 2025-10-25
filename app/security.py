import bcrypt
import uuid

users_db = {}
sessions_db = {}

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

def verify_password(stored_password, provided_password):
    return bcrypt.checkpw(provided_password.encode('utf-8'), stored_password)

def register_user(username, password):
    if username in users_db:
        return False, "Username already exists."
    users_db[username] = hash_password(password)
    return True, "User registered successfully."

def login_user(username, password):
    if username not in users_db:
        return None, "User not found."
    if verify_password(users_db[username], password):
        session_id = str(uuid.uuid4())
        sessions_db[session_id] = username
        return session_id, "Login successful."
    return None, "Invalid password."

def validate_session(session_id):
    return session_id in sessions_db
