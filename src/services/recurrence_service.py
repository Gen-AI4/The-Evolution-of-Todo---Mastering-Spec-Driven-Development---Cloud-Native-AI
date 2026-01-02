from datetime import datetime
from typing import Optional
from src.models.task import Task, TaskStatus
from src.models.recurrence import RecurrencePattern, RecurrenceFrequency


class RecurrenceService:
    """
    Service for handling recurring tasks and generating next occurrences.
    """

    @staticmethod
    def generate_next_occurrence(task: Task) -> Optional[dict]:
        """
        Generate the next occurrence of a recurring task based on its recurrence pattern.

        Args:
            task (Task): The completed recurring task

        Returns:
            Optional[dict]: Dictionary with task properties for the next occurrence,
                           or None if recurrence should end
        """
        if not task.has_recurrence():
            return None

        recurrence_pattern = task.recurrence_pattern

        # Check if recurrence should end
        if RecurrenceService._should_end_recurrence(task):
            return None

        # Calculate the next occurrence date
        next_due_date = RecurrenceService._calculate_next_date(task.due_date, recurrence_pattern)

        if next_due_date is None:
            return None

        # Return the properties for the next occurrence
        return {
            'title': task.title,
            'due_date': next_due_date,
            'recurrence_pattern': recurrence_pattern,
            'priority': task.priority,
            'tags': task.tags.copy() if task.tags else []
        }

    @staticmethod
    def _calculate_next_date(current_date: Optional[datetime], pattern: RecurrencePattern) -> Optional[datetime]:
        """
        Calculate the next date based on the current date and recurrence pattern.

        Args:
            current_date (Optional[datetime]): The current date
            pattern (RecurrencePattern): The recurrence pattern

        Returns:
            Optional[datetime]: The next occurrence date, or None if calculation fails
        """
        if current_date is None:
            # If there's no current date, use today as the starting point
            current_date = datetime.now()

        from dateutil.relativedelta import relativedelta

        if pattern.frequency == RecurrenceFrequency.DAILY:
            return current_date + relativedelta(days=pattern.interval)
        elif pattern.frequency == RecurrenceFrequency.WEEKLY:
            return current_date + relativedelta(weeks=pattern.interval)
        elif pattern.frequency == RecurrenceFrequency.MONTHLY:
            return current_date + relativedelta(months=pattern.interval)
        elif pattern.frequency == RecurrenceFrequency.YEARLY:
            return current_date + relativedelta(years=pattern.interval)
        else:
            # Unknown frequency
            return None

    @staticmethod
    def _should_end_recurrence(task: Task) -> bool:
        """
        Check if a recurring task should stop generating new occurrences.

        Args:
            task (Task): The recurring task to check

        Returns:
            bool: True if recurrence should end, False otherwise
        """
        if not task.has_recurrence():
            return True

        pattern = task.recurrence_pattern

        # Check if end date is reached
        if pattern.end_date and datetime.now() >= pattern.end_date:
            return True

        # Check if occurrence count limit is reached
        # Note: This assumes we have a way to track occurrence count, which would need to be implemented
        # For now, we'll just check if there's a limit and assume it's not exceeded
        if pattern.occurrence_count is not None:
            # This would require tracking how many occurrences have been created
            # For now, we'll return False as we don't have occurrence tracking implemented
            pass

        return False

    @staticmethod
    def validate_recurrence_pattern(pattern: RecurrencePattern) -> bool:
        """
        Validate a recurrence pattern.

        Args:
            pattern (RecurrencePattern): The recurrence pattern to validate

        Returns:
            bool: True if the pattern is valid, False otherwise
        """
        try:
            if pattern.interval <= 0:
                return False

            if pattern.end_date is not None and pattern.occurrence_count is not None:
                return False  # Both end_date and occurrence_count cannot be set

            return True
        except Exception:
            return False

    @staticmethod
    def get_occurrence_count(task: Task) -> int:
        """
        Get the number of occurrences for a recurring task.
        Note: This is a simplified implementation. A full implementation would require
        tracking all occurrences in storage.

        Args:
            task (Task): The recurring task

        Returns:
            int: The number of occurrences (placeholder implementation)
        """
        # This is a placeholder - in a real implementation, this would require
        # tracking all occurrences in storage
        return 1