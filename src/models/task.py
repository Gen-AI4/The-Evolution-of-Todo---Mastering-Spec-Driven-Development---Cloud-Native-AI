from datetime import datetime
from typing import List, Optional
from enum import Enum
from dataclasses import dataclass
from .recurrence import RecurrencePattern, RecurrenceFrequency


class TaskStatus(Enum):
    """
    Represents the status of a task.
    """
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """
    Represents a single todo item with id, title, and completed attributes.
    """

    id: int
    title: str
    status: TaskStatus = TaskStatus.PENDING
    due_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    recurrence_pattern: Optional[RecurrencePattern] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    priority: Optional[str] = "medium"
    tags: List[str] = None

    def __post_init__(self):
        """
        Initialize the Task object and set default values.
        """
        if self.tags is None:
            self.tags = []

        if self.created_at is None:
            from src.lib.timezone_utils import get_current_time_utc
            self.created_at = get_current_time_utc()

        if self.updated_at is None:
            self.updated_at = self.created_at

        # Validate required fields
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("task_id must be a positive integer")

        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("title must be a non-empty string")

        if not isinstance(self.status, TaskStatus):
            raise ValueError("status must be a TaskStatus enum value")

    def mark_completed(self):
        """
        Mark the task as completed and update the completed_at timestamp.
        """
        from src.lib.timezone_utils import get_current_time_utc
        self.status = TaskStatus.COMPLETED
        self.completed_at = get_current_time_utc()
        self.updated_at = get_current_time_utc()

    def mark_pending(self):
        """
        Mark the task as pending.
        """
        from src.lib.timezone_utils import get_current_time_utc
        self.status = TaskStatus.PENDING
        self.updated_at = get_current_time_utc()

    def is_overdue(self) -> bool:
        """
        Check if the task is overdue (due date is in the past and task is not completed).

        Returns:
            bool: True if the task is overdue, False otherwise
        """
        if self.due_date and self.status == TaskStatus.PENDING:
            from src.lib.timezone_utils import get_current_time_utc
            return self.due_date < get_current_time_utc()
        return False

    def is_due_today(self) -> bool:
        """
        Check if the task is due today.

        Returns:
            bool: True if the task is due today, False otherwise
        """
        if self.due_date and self.status == TaskStatus.PENDING:
            from src.lib.timezone_utils import get_current_time_utc
            return self.due_date.date() == get_current_time_utc().date()

    def is_due_soon(self, days: int = 1) -> bool:
        """
        Check if the task is due within the specified number of days.

        Args:
            days (int): Number of days to check (default: 1)

        Returns:
            bool: True if the task is due within the specified days, False otherwise
        """
        if self.due_date and self.status == TaskStatus.PENDING:
            from datetime import timedelta
            from src.lib.timezone_utils import get_current_time_utc
            current_time = get_current_time_utc()
            soon_date = current_time + timedelta(days=days)
            return current_time <= self.due_date <= soon_date

    def has_recurrence(self) -> bool:
        """
        Check if the task has a recurrence pattern.

        Returns:
            bool: True if the task has a recurrence pattern, False otherwise
        """
        return self.recurrence_pattern is not None