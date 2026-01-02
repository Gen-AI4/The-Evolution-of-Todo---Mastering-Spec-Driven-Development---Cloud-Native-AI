from datetime import datetime
from typing import Optional, List, Tuple
from src.models.task import Task, TaskStatus
from src.models.recurrence import RecurrencePattern, RecurrenceFrequency
from src.services.date_parser_service import DateParserService


class AddCommand:
    """
    Command for adding new tasks with due dates and recurrence patterns.
    """

    def __init__(self, task_manager):
        """
        Initialize the AddCommand with a task manager.

        Args:
            task_manager: The task manager to use for adding tasks
        """
        self.task_manager = task_manager

    def parse_args(self, command_string: str) -> Tuple[str, Optional[datetime], Optional[RecurrencePattern], str, List[str]]:
        """
        Parse command string for add command arguments.

        Args:
            command_string (str): The full command string after 'add'

        Returns:
            tuple: (title, due_date, recurrence_pattern, priority, tags) where title is the task title
                   and the others are optional parameters
        """
        # Split the command into parts
        parts = command_string.split()
        title_parts = []
        due_date_str = None
        recurrence_str = None
        priority = "medium"
        tags = []

        i = 0
        while i < len(parts):
            part = parts[i]

            if part in ['--due', '--due-date'] and i + 1 < len(parts):
                due_date_str = parts[i + 1]
                i += 2  # Skip both the flag and its value
                continue
            elif part in ['--recur', '--recurrence'] and i + 1 < len(parts):
                recurrence_str = parts[i + 1]
                i += 2  # Skip both the flag and its value
                continue
            elif part in ['--priority', '-p'] and i + 1 < len(parts):
                priority = parts[i + 1].lower()
                if priority not in ['high', 'medium', 'low']:
                    raise ValueError(f"Invalid priority: {priority}. Must be one of: high, medium, low")
                i += 2  # Skip both the flag and its value
                continue
            elif part in ['--tag', '-t'] and i + 1 < len(parts):
                tag = parts[i + 1]
                tags.append(tag)
                i += 2  # Skip both the flag and its value
                continue
            else:
                # This is part of the title
                title_parts.append(part)
                i += 1

        title = ' '.join(title_parts)

        # Parse due date if provided
        due_date = None
        if due_date_str:
            due_date = DateParserService.parse_natural_date(due_date_str)
            if due_date is None:
                raise ValueError(f"Invalid date format: {due_date_str}. Use natural language (e.g., 'tomorrow', 'next Friday') or ISO format (e.g., '2024-01-01')")

        # Parse recurrence pattern if provided
        recurrence_pattern = None
        if recurrence_str:
            recurrence_pattern = self._parse_recurrence_pattern(recurrence_str)
            if recurrence_pattern is None:
                raise ValueError(f"Invalid recurrence pattern: {recurrence_str}. Must be one of: daily, weekly, monthly, yearly")

        return title.strip(), due_date, recurrence_pattern, priority, tags

    def _parse_recurrence_pattern(self, recurrence_str: str) -> Optional[RecurrencePattern]:
        """
        Parse a recurrence pattern string.

        Args:
            recurrence_str (str): The recurrence pattern string (e.g., 'daily', 'weekly')

        Returns:
            Optional[RecurrencePattern]: The parsed recurrence pattern, or None if invalid
        """
        frequency_map = {
            'daily': RecurrenceFrequency.DAILY,
            'weekly': RecurrenceFrequency.WEEKLY,
            'monthly': RecurrenceFrequency.MONTHLY,
            'yearly': RecurrenceFrequency.YEARLY
        }

        if recurrence_str.lower() in frequency_map:
            return RecurrencePattern(frequency=frequency_map[recurrence_str.lower()])
        else:
            return None

    def execute(self, command_string: str):
        """
        Execute the add command with the given arguments.

        Args:
            command_string (str): The full command string after 'add'

        Returns:
            str: Result message
        """
        try:
            title, due_date, recurrence_pattern, priority, tags = self.parse_args(command_string)

            if not title:
                return "Error: Task title cannot be empty. Usage: add <task title>"

            # Create and add the task
            task = Task(
                id=self.task_manager.get_next_id(),
                title=title,
                status=TaskStatus.PENDING,
                due_date=due_date,
                recurrence_pattern=recurrence_pattern,
                priority=priority,
                tags=tags
            )

            added_task = self.task_manager.add_task(task)

            result = f"Task added: {added_task.id} {added_task.title}"

            if added_task.priority != "medium":
                result += f"\n  Priority: {added_task.priority}"
            if added_task.tags:
                result += f"\n  Tags: {', '.join(added_task.tags)}"
            if added_task.due_date:
                from src.lib.date_parser import format_date_for_display
                result += f"\n  Due Date: {format_date_for_display(added_task.due_date)}"
            if added_task.recurrence_pattern:
                result += f"\n  Recurrence: {added_task.recurrence_pattern.frequency.value}"

            return result

        except ValueError as e:
            return f"Error: {e}"
        except Exception as e:
            return f"An unexpected error occurred: {e}"