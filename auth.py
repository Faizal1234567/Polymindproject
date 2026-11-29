# auth.py
import bcrypt
from db import get_user_by_email

def check_password(password: str, pw_hash: bytes) -> bool:
    """
    Compare password with stored hash.
    """
    try:
        return bcrypt.checkpw(password.encode("utf-8"), pw_hash)
    except:
        return False


def login_user(email, password):
    """
    Validate user email + password.
    """
    user = get_user_by_email(email)
    if not user:
        return False, None, "❌ User not found"

    uid, mail, pw_hash = user
    if check_password(password, pw_hash):
        return True, uid, "✅ Login success"
    return False, None, "❌ Wrong password"
