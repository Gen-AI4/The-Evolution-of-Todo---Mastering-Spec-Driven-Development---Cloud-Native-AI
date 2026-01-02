from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from enum import Enum


class RecurrenceFrequency(Enum):
    """
    Represents the frequency of a recurring task.
    """
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


@dataclass
class RecurrencePattern:
    """
    Represents a recurrence pattern for recurring tasks.

    Fields:
    - frequency (RecurrenceFrequency): How often the task recurs (daily, weekly, monthly, yearly)
    - interval (int): How many periods between occurrences (default: 1)
    - end_date (Optional[datetime]): Optional date when recurrence ends
    - occurrence_count (Optional[int]): Optional maximum number of occurrences
    """

    frequency: RecurrenceFrequency
    interval: int = 1
    end_date: Optional[datetime] = None
    occurrence_count: Optional[int] = None

    def __post_init__(self):
        """
        Validate the recurrence pattern after initialization.
        """
        if self.interval <= 0:
            raise ValueError("Interval must be a positive integer")

        if self.end_date is not None and self.occurrence_count is not None:
            raise ValueError("end_date and occurrence_count cannot both be set")

    def validate(self):
        """
        Validate the recurrence pattern.

        Returns:
            bool: True if the pattern is valid, False otherwise
        """
        try:
            self.__post_init__()
            return True
        except ValueError:
            return False