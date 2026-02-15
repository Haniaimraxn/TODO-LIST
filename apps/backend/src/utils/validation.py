import re
from typing import Dict, Any


def validate_password_strength(password: str) -> Dict[str, Any]:
    """
    Validates password strength based on requirements:
    - At least 8 characters
    - Mixed case (uppercase and lowercase)
    - Contains numbers
    
    Returns a dictionary with 'valid' boolean and 'errors' list
    """
    errors = []
    
    if len(password) < 8:
        errors.append("Password must be at least 8 characters long")
    
    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least one lowercase letter")
    
    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain at least one uppercase letter")
    
    if not re.search(r"\d", password):
        errors.append("Password must contain at least one number")
    
    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


def validate_email_format(email: str) -> bool:
    """
    Validates email format using a basic regex pattern
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None