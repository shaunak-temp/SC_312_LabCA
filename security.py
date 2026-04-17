import bcrypt

# 🔐 Password Strength Validation
def validate_password(password: str) -> bool:
    if len(password) < 6:
        return False
    if password.isdigit():
        return False
    return True


# 🔐 Hash Password
def hash_password(password: str) -> str:
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed.decode()


# 🔐 Verify Password
def verify_password(password: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode(), hashed.encode())

    except Exception:
        return False


# 🔐 Optional: Generate simple token (if needed)
import uuid

def generate_token() -> str:
    return str(uuid.uuid4())