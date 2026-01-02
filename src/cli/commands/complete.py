from typing import Optional
from datetime import datetime
from src.models.task import Task, TaskStatus
from src.services.recurrence_service import RecurrenceService


class CompleteCommand:
    """
    Command for completing tasks and handling recurring tasks.
    """

    def __init__(self, task_manager):
        """
        Initialize the CompleteCommand with a task manager.

        Args:
            task_manager: The task manager to use for completing tasks
        """
        self.task_manager = task_manager

    def execute(self, command_string: str):
        """
        Execute the complete command with the given arguments.

        Args:
            command_string (str): The full command string after 'complete'

        Returns:
            str: Result message
        """
        if not command_string.strip():
            return "Error: Missing task ID. Usage: complete <id>"

        try:
            # Parse the task ID
            task_id = int(command_string.strip())

            # Find the task
            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                return f"Error: Task ID {task_id} not found"

            # Mark the task as completed
            task.mark_completed()

            # Check if the task has recurrence and generate the next occurrence
            next_task_props = None
            if task.has_recurrence():
                next_task_props = RecurrenceService.generate_next_occurrence(task)
                if next_task_props:
                    # Create a new task with the next available ID
                    next_task = Task(
                        id=self.task_manager.get_next_id(),
                        title=next_task_props['title'],
                        status=TaskStatus.PENDING,
                        due_date=next_task_props['due_date'],
                        recurrence_pattern=next_task_props['recurrence_pattern'],
                        priority=next_task_props['priority'],
                        tags=next_task_props['tags'],
                        created_at=getattr(task, 'created_at', None),  # Use original creation time if available
                        updated_at=getattr(task, 'updated_at', None)
                    )
                    # Add the new recurring task
                    self.task_manager.add_task(next_task)

            # Update the task in the task manager
            self.task_manager.update_task(task)

            result = f"Task {task_id} marked as completed."

            # If it was a recurring task, mention the new instance
            if next_task:
                result += f"\nNew instance of recurring task created with ID: {next_task.id}"

            return result

        except ValueError:
            return "Error: Invalid task ID. Usage: complete <id>"
        except Exception as e:
            return f"An unexpected error occurred: {e}"

    def parse_args(self, command_string: str) -> int:
        """
        Parse command string for complete command arguments.

        Args:
            command_string (str): The full command string after 'complete'

        Returns:
            int: The task ID to complete
        """
        if not command_string.strip():
            raise ValueError("Missing task ID")

        try:
            return int(command_string.strip())
        except ValueError:
            raise ValueError("Invalid task ID")