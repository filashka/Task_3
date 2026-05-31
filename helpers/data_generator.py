from uuid import uuid4

from data import DEFAULT_PASSWORD


def generate_user():
    unique = uuid4().hex
    return {
        "email": f"stellar_{unique}@example.com",
        "password": DEFAULT_PASSWORD,
        "name": f"User {unique[:8]}",
    }
