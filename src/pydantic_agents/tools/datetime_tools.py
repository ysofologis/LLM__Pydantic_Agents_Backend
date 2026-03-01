"""
Date and Time Tools for Pydantic AI Agents.
"""

import datetime
from typing import Optional


def get_current_date() -> str:
    """
    Get the current date.

    Returns:
        Current date in YYYY-MM-DD format
    """
    return datetime.datetime.now().strftime("%Y-%m-%d")


def get_current_time() -> str:
    """
    Get the current time.

    Returns:
        Current time in HH:MM:SS format
    """
    return datetime.datetime.now().strftime("%H:%M:%S")


def get_current_datetime() -> str:
    """
    Get the current date and time.

    Returns:
        Current date and time in ISO format
    """
    return datetime.datetime.now().isoformat()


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
        Number of days between the dates (absolute value)
    """
    d1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
    d2 = datetime.datetime.strptime(date2, "%Y-%m-%d")
    return abs((d2 - d1).days)


def add_days_to_date(date_str: str, days: int) -> str:
    """
    Add days to a date.

    Args:
        date_str: Date in YYYY-MM-DD format
        days: Number of days to add (can be negative)

    Returns:
        Resulting date in YYYY-MM-DD format
    """
    date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    result = date + datetime.timedelta(days=days)
    return result.strftime("%Y-%m-%d")


def is_leap_year(year: int) -> bool:
    """
    Check if a year is a leap year.

    Args:
        year: The year to check

    Returns:
        True if leap year, False otherwise
    """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def get_days_in_month(year: int, month: int) -> int:
    """
    Get the number of days in a given month.

    Args:
        year: The year
        month: The month (1-12)

    Returns:
        Number of days in the month
    """
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        return 29 if is_leap_year(year) else 28
    else:
        raise ValueError("Month must be between 1 and 12")


def format_date(date_str: str, format_str: str = "%Y-%m-%d") -> str:
    """
    Format a date string according to a format.

    Args:
        date_str: Input date string
        format_str: Target format string

    Returns:
        Formatted date string
    """
    date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    return date_obj.strftime(format_str)
