from typing import List
from src.services.notification_service import NotificationService
from src.models.task import Task


class NotifyCommand:
    """
    Command for notifying users about due tasks.
    """

    def __init__(self, task_manager):
        """
        Initialize the NotifyCommand with a task manager.

        Args:
            task_manager: The task manager to use for checking tasks
        """
        self.task_manager = task_manager

    def execute(self, command_string: str = ""):
        """
        Execute the notify command to summarize urgent tasks.

        Args:
            command_string (str): The command string (not used for this command)

        Returns:
            str: Result message with notification summary
        """
        try:
            # Get all tasks
            tasks = self.task_manager.list_tasks()

            # Get the notification summary
            summary = NotificationService.get_notification_summary(tasks)

            # Check for overdue and due-today tasks for detailed listing
            overdue_tasks = NotificationService.check_overdue_tasks(tasks)
            due_today_tasks = NotificationService.check_due_today_tasks(tasks)

            result = f"📋 {summary}\n"

            if overdue_tasks:
                result += f"\n🔴 Overdue Tasks:\n"
                for task in overdue_tasks:
                    result += f"  - {task.id}. {task.title} (Due: {task.due_date.strftime('%Y-%m-%d %H:%M')})\n"

            if due_today_tasks:
                result += f"\n🟡 Tasks Due Today:\n"
                for task in due_today_tasks:
                    result += f"  - {task.id}. {task.title} (Due: {task.due_date.strftime('%Y-%m-%d %H:%M')})\n"

            # Optionally send OS notifications for urgent tasks
            urgent_tasks = overdue_tasks + due_today_tasks
            for task in urgent_tasks:
                # Attempt to send notification (will fail silently on unsupported platforms)
                NotificationService.send_notification(task)

            return result.strip()

        except Exception as e:
            return f"An unexpected error occurred: {e}"