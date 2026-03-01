"""
Text Tools for Pydantic AI Agents.
"""

from typing import Optional


def word_count(text: str) -> int:
    """
    Count the number of words in text.

    Args:
        text: Input text string

    Returns:
        Number of words in the text
    """
    if not text:
        return 0
    return len(text.split())


def char_count(text: str) -> int:
    """
    Count the number of characters in text.

    Args:
        text: Input text string

    Returns:
        Number of characters in the text
    """
    return len(text)


def reverse_text(text: str) -> str:
    """
    Reverse the text.

    Args:
        text: Input text string

    Returns:
        Reversed text
    """
    return text[::-1]


def upper_case(text: str) -> str:
    """
    Convert text to uppercase.

    Args:
        text: Input text string

    Returns:
        Text in uppercase
    """
    return text.upper()


def lower_case(text: str) -> str:
    """
    Convert text to lowercase.

    Args:
        text: Input text string

    Returns:
        Text in lowercase
    """
    return text.lower()


def capitalize(text: str) -> str:
    """
    Capitalize the first letter of each word.

    Args:
        text: Input text string

    Returns:
        Text with capitalized words
    """
    return text.title()


def strip_whitespace(text: str) -> str:
    """
    Remove leading and trailing whitespace from text.

    Args:
        text: Input text string

    Returns:
        Text without leading/trailing whitespace
    """
    return text.strip()


def replace_text(text: str, old: str, new: str) -> str:
    """
    Replace occurrences of old substring with new substring.

    Args:
        text: Input text string
        old: Substring to replace
        new: Replacement substring

    Returns:
        Text with replacements made
    """
    return text.replace(old, new)


def count_occurrences(text: str, substring: str) -> int:
    """
    Count occurrences of substring in text.

    Args:
        text: Input text string
        substring: Substring to count

    Returns:
        Number of occurrences
    """
    return text.count(substring)


def truncate_text(text: str, max_length: int, suffix: str = "...") -> str:
    """
    Truncate text to a maximum length.

    Args:
        text: Input text string
        max_length: Maximum length of output
        suffix: Suffix to add if truncated

    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def extract_emails(text: str) -> list[str]:
    """
    Extract email addresses from text.

    Args:
        text: Input text string

    Returns:
        List of email addresses found
    """
    import re

    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


def extract_urls(text: str) -> list[str]:
    """
    Extract URLs from text.

    Args:
        text: Input text string

    Returns:
        List of URLs found
    """
    import re

    pattern = r"https?://[^\s]+"
    return re.findall(pattern, text)
