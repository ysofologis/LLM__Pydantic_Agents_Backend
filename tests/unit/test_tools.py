"""
Unit tests for tools in Pydantic AI Agents.
"""

import pytest

from pydantic_agents.tools import datetime_tools, math_tools, text_tools


class TestDateTimeTools:
    """Tests for date and time tools."""

    def test_get_current_date(self) -> None:
        """Test get_current_date returns valid date format."""
        result = datetime_tools.get_current_date()

        # Should be in YYYY-MM-DD format
        parts = result.split("-")
        assert len(parts) == 3
        assert len(parts[0]) == 4
        assert len(parts[1]) == 2
        assert len(parts[2]) == 2

    def test_get_current_time(self) -> None:
        """Test get_current_time returns valid time format."""
        result = datetime_tools.get_current_time()

        # Should be in HH:MM:SS format
        parts = result.split(":")
        assert len(parts) == 3
        assert len(parts[0]) == 2
        assert len(parts[1]) == 2

    def test_calculate_days_between(self) -> None:
        """Test days between calculation."""
        days = datetime_tools.calculate_days_between("2024-01-01", "2024-01-10")

        assert days == 9

    def test_add_days_to_date(self) -> None:
        """Test adding days to date."""
        result = datetime_tools.add_days_to_date("2024-01-01", 5)

        assert result == "2024-01-06"

    def test_is_leap_year(self) -> None:
        """Test leap year detection."""
        assert datetime_tools.is_leap_year(2024) is True
        assert datetime_tools.is_leap_year(2023) is False
        assert datetime_tools.is_leap_year(2000) is True
        assert datetime_tools.is_leap_year(1900) is False


class TestMathTools:
    """Tests for math tools."""

    def test_add(self) -> None:
        """Test addition."""
        assert math_tools.add(2, 3) == 5
        assert math_tools.add(-1, 1) == 0

    def test_subtract(self) -> None:
        """Test subtraction."""
        assert math_tools.subtract(5, 3) == 2
        assert math_tools.subtract(3, 5) == -2

    def test_multiply(self) -> None:
        """Test multiplication."""
        assert math_tools.multiply(3, 4) == 12
        assert math_tools.multiply(-2, 3) == -6

    def test_divide(self) -> None:
        """Test division."""
        assert math_tools.divide(10, 2) == 5
        assert math_tools.divide(7, 2) == 3.5

    def test_divide_by_zero(self) -> None:
        """Test division by zero raises error."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            math_tools.divide(10, 0)

    def test_power(self) -> None:
        """Test power operation."""
        assert math_tools.power(2, 3) == 8
        assert math_tools.power(5, 0) == 1

    def test_square_root(self) -> None:
        """Test square root."""
        assert math_tools.square_root(4) == 2
        assert math_tools.square_root(9) == 3

    def test_square_root_negative(self) -> None:
        """Test square root of negative raises error."""
        with pytest.raises(ValueError, match="Cannot calculate square root"):
            math_tools.square_root(-1)


class TestTextTools:
    """Tests for text tools."""

    def test_word_count(self) -> None:
        """Test word counting."""
        assert text_tools.word_count("hello world") == 2
        assert text_tools.word_count("one") == 1
        assert text_tools.word_count("") == 0

    def test_reverse_text(self) -> None:
        """Test text reversal."""
        assert text_tools.reverse_text("hello") == "olleh"
        assert text_tools.reverse_text("") == ""

    def test_upper_case(self) -> None:
        """Test uppercase conversion."""
        assert text_tools.upper_case("hello") == "HELLO"
        assert text_tools.upper_case("Hello") == "HELLO"

    def test_lower_case(self) -> None:
        """Test lowercase conversion."""
        assert text_tools.lower_case("HELLO") == "hello"
        assert text_tools.lower_case("Hello") == "hello"

    def test_truncate_text(self) -> None:
        """Test text truncation."""
        result = text_tools.truncate_text("hello world", 8)
        assert len(result) <= 8
        assert "..." in result

    def test_extract_emails(self) -> None:
        """Test email extraction."""
        emails = text_tools.extract_emails("Contact: test@example.com")
        assert len(emails) == 1
        assert emails[0] == "test@example.com"
