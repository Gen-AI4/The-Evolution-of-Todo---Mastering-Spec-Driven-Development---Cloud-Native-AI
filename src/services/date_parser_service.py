from datetime import datetime
from typing import Optional
from src.lib.date_parser import parse_natural_date
from src.lib.timezone_utils import convert_to_utc


class DateParserService:
    """
    Service for parsing natural language dates and handling date-related operations.
    """

    @staticmethod
    def parse_natural_date(input_str: str) -> Optional[datetime]:
        """
        Parse a natural language date string and return a datetime object in UTC.

        Args:
            input_str (str): Natural language date string (e.g., "tomorrow", "next Friday", "2024-01-01")

        Returns:
            Optional[datetime]: Parsed datetime object in UTC, or None if parsing fails
        """
        try:
            parsed_date = parse_natural_date(input_str)
            if parsed_date:
                # Convert to UTC for consistent storage
                return convert_to_utc(parsed_date)
            return None
        except Exception:
            # If parsing fails, return None
            return None

    @staticmethod
    def validate_date_string(date_str: str) -> bool:
        """
        Validate if a date string is in a recognized format.

        Args:
            date_str (str): Date string to validate

        Returns:
            bool: True if the date string is valid, False otherwise
        """
        return DateParserService.parse_natural_date(date_str) is not None

    @staticmethod
    def format_for_storage(dt: datetime) -> str:
        """
        Format a datetime object for consistent storage (ISO 8601 format in UTC).

        Args:
            dt (datetime): The datetime object to format

        Returns:
            str: Formatted datetime string in ISO 8601 format
        """
        if dt.tzinfo != datetime.timezone.utc:
            dt = convert_to_utc(dt)
        return dt.isoformat()

    @staticmethod
    def is_past_date(dt: Optional[datetime]) -> bool:
        """
        Check if a datetime is in the past.

        Args:
            dt (Optional[datetime]): The datetime to check

        Returns:
            bool: True if the datetime is in the past, False otherwise
        """
        if dt is None:
            return False
        return dt < datetime.now(dt.tzinfo) if dt.tzinfo else dt < datetime.now()