"""
Base tools for Pydantic AI Agents.
"""

import datetime
import random
from typing import Any, Optional


def get_current_time() -> str:
    """
    Get the current time.

    Returns:
        Current time in ISO format
    """
    return datetime.datetime.now().isoformat()


def get_current_date() -> str:
    """
    Get the current date.

    Returns:
        Current date in YYYY-MM-DD format
    """
    return datetime.datetime.now().strftime("%Y-%m-%d")


def get_current_weekday() -> str:
    """
    Get the current day of the week.

    Returns:
        Full name of current weekday (e.g., "Monday")
    """
    return datetime.datetime.now().strftime("%A")


def calculate_days_between(date1: str, date2: str) -> int:
    """
    Calculate the number of days between two dates.

    Args:
        date1: First date in YYYY-MM-DD format
        date2: Second date in YYYY-MM-DD format

    Returns:
        Number of days between the dates
    """
    d1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
    d2 = datetime.datetime.strptime(date2, "%Y-%m-%d")
    return abs((d2 - d1).days)


def generate_id() -> str:
    """
    Generate a unique identifier.

    Returns:
        A unique string ID
    """
    import uuid

    return str(uuid.uuid4())


def generate_random_int(min_val: int = 0, max_val: int = 100) -> int:
    """
    Generate a random integer.

    Args:
        min_val: Minimum value (inclusive)
        max_val: Maximum value (inclusive)

    Returns:
        Random integer in the specified range
    """
    return random.randint(min_val, max_val)


def generate_random_float(min_val: float = 0.0, max_val: float = 1.0) -> float:
    """
    Generate a random float.

    Args:
        min_val: Minimum value (inclusive)
        max_val: Maximum value (inclusive)

    Returns:
        Random float in the specified range
    """
    return random.uniform(min_val, max_val)
