import re
import bcrypt

def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

def check_password(hashed, plain):
    return bcrypt.checkpw(plain.encode('utf-8'), hashed)
