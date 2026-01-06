"""Validation utilities for chip configuration."""

from typing import Any


def validate_register_address(address: int) -> bool:
    """
    Validate register address.
    
    Args:
        address: Register address to validate
        
    Returns:
        True if valid (0x00 to 0x0F)
    """
    return 0x00 <= address <= 0x0F


def validate_register_value(value: int) -> bool:
    """
    Validate register value.
    
    Args:
        value: Register value to validate
        
    Returns:
        True if valid (0-255)
    """
    return 0 <= value <= 255


def validate_gain(gain_db: float, min_db: float = -12, max_db: float = 30) -> bool:
    """
    Validate gain value in dB.
    
    Args:
        gain_db: Gain in dB
        min_db: Minimum gain
        max_db: Maximum gain
        
    Returns:
        True if valid
    """
    return min_db <= gain_db <= max_db

