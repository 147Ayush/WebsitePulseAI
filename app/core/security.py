"""
Security utilities for WebsitePulseAI.

This module handles:
- Password hashing
- Password verification

It ensures that plaintext passwords are NEVER stored in the database.
"""

from passlib.context import CryptContext

# ============================================================
# Password hashing configuration
# ============================================================

pwd_context = CryptContext(
    schemes = ["bcrypt"],
    deprecated = 'auto'
)

# ============================================================
# Hash password
# ============================================================

def hash_password(password: str) -> str:
    """
    Hash a plaintext password.

    Purpose:
        Converts a user password into a secure hash before storing
        it in the database.

    How it works:
        Uses bcrypt via passlib to generate a salted hash.

    Why it's needed:
        Prevents storing sensitive plaintext passwords and protects
        users even if the database is compromised.

    Args:
        password (str): Plain text password from user input.

    Returns:
        str: Secure hashed password.
    """
    return pwd_context.hash(password)

# ============================================================
# Verify password
# ============================================================

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plaintext password against a stored hash.

    Purpose:
        Used during login to validate user credentials.

    How it works:
        Hashes the input password and compares it with stored hash
        using bcrypt's verification mechanism.

    Args:
        plain_password (str): Password entered by user.
        hashed_password (str): Stored hashed password from DB.

    Returns:
        bool: True if password matches, False otherwise.
    """

    return pwd_context.verify(plain_password, hashed_password)


