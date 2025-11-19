import bcrypt
from typing import Tuple, Optional
import random

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against a hash"""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def geocode_address(address: str) -> Tuple[Optional[float], Optional[float]]:
    """
    Mock geocoding function that returns approximate coordinates.
    In production, use a real geocoding service like OpenCage, Nominatim, or Google Maps.
    """
    # Mock implementation - returns random coordinates in a realistic range
    # For demo purposes, returning coordinates in USA range
    lat = round(random.uniform(25.0, 49.0), 6)
    lon = round(random.uniform(-125.0, -65.0), 6)
    
    return lat, lon
