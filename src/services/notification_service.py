from datetime import datetime, timedelta
from typing import List
from src.models.task import Task, TaskStatus
import platform
import subprocess
import os


class NotificationService:
    """
    Service for handling notifications for due tasks.
    """

    @staticmethod
    def check_due_tasks(tasks: List[Task]) -> List[Task]:
        """
        Check for tasks that are due today or overdue.

        Args:
            tasks (List[Task]): List of tasks to check

        Returns:
            List[Task]: List of tasks that are due today or overdue
        """
        due_tasks = []
        now = datetime.now()

        for task in tasks:
            if task.status == TaskStatus.COMPLETED:
                continue

            if task.due_date:
                # Check if task is overdue (due date is in the past)
                if task.due_date < now:
                    due_tasks.append(task)
                # Check if task is due today
                elif task.due_date.date() == now.date():
                    due_tasks.append(task)

        return due_tasks

    @staticmethod
    def check_overdue_tasks(tasks: List[Task]) -> List[Task]:
        """
        Check for tasks that are overdue.

        Args:
            tasks (List[Task]): List of tasks to check

        Returns:
            List[Task]: List of tasks that are overdue
        """
        overdue_tasks = []
        now = datetime.now()

        for task in tasks:
            if task.status == TaskStatus.COMPLETED:
                continue

            if task.due_date and task.due_date < now:
                overdue_tasks.append(task)

        return overdue_tasks

    @staticmethod
    def check_due_today_tasks(tasks: List[Task]) -> List[Task]:
        """
        Check for tasks that are due today.

        Args:
            tasks (List[Task]): List of tasks to check

        Returns:
            List[Task]: List of tasks that are due today
        """
        due_today_tasks = []
        now = datetime.now()

        for task in tasks:
            if task.status == TaskStatus.COMPLETED:
                continue

            if task.due_date and task.due_date.date() == now.date():
                due_today_tasks.append(task)

        return due_today_tasks

    @staticmethod
    def check_due_soon_tasks(tasks: List[Task], days: int = 1) -> List[Task]:
        """
        Check for tasks that are due within the specified number of days.

        Args:
            tasks (List[Task]): List of tasks to check
            days (int): Number of days to check (default: 1)

        Returns:
            List[Task]: List of tasks that are due within the specified days
        """
        due_soon_tasks = []
        now = datetime.now()
        future_date = now + timedelta(days=days)

        for task in tasks:
            if task.status == TaskStatus.COMPLETED:
                continue

            if task.due_date and now <= task.due_date <= future_date:
                due_soon_tasks.append(task)

        return due_soon_tasks

    @staticmethod
    def send_notification(task: Task) -> bool:
        """
        Send an OS-level notification for a task.

        Args:
            task (Task): The task to notify about

        Returns:
            bool: True if notification was sent successfully, False otherwise
        """
        try:
            title = "Todo App Notification"
            message = f"Task '{task.title}' is due soon!"

            system = platform.system()

            if system == "Linux":
                # Use notify-send for Linux
                result = subprocess.run([
                    "notify-send", title, message
                ], capture_output=True)
                return result.returncode == 0
            elif system == "Darwin":  # macOS
                # Use osascript for macOS
                script = f'display notification "{message}" with title "{title}"'
                result = subprocess.run([
                    "osascript", "-e", script
                ], capture_output=True)
                return result.returncode == 0
            elif system == "Windows":
                # Use PowerShell for Windows
                script = f'''
                [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null
                $template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02)
                $textContent = $template.GetElementsByTagName("text")
                $textContent[0].AppendChild($template.CreateTextNode("{title}")) > $null
                $textContent[1].AppendChild($template.CreateTextNode("{message}")) > $null
                $toast = [Windows.UI.Notifications.ToastNotification]::new($template)
                [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("TodoApp").Show($toast)
                '''
                result = subprocess.run([
                    "powershell", "-Command", script
                ], capture_output=True, shell=True)
                return result.returncode == 0
            else:
                # Unsupported platform
                return False
        except Exception:
            # If notification fails, return False
            return False

    @staticmethod
    def get_notification_summary(tasks: List[Task]) -> str:
        """
        Get a summary of due tasks for display.

        Args:
            tasks (List[Task]): List of tasks to check

        Returns:
            str: Formatted summary of due tasks
        """
        due_tasks = NotificationService.check_due_tasks(tasks)
        overdue_tasks = NotificationService.check_overdue_tasks(tasks)
        due_today_tasks = NotificationService.check_due_today_tasks(tasks)
        due_soon_tasks = NotificationService.check_due_soon_tasks(tasks, 1)

        summary = []
        if overdue_tasks:
            summary.append(f"🔴 {len(overdue_tasks)} overdue task(s)")
        if due_today_tasks:
            summary.append(f"🟡 {len(due_today_tasks)} task(s) due today")
        if due_soon_tasks and len(due_soon_tasks) > len(due_today_tasks):
            # Only add 'due soon' if there are tasks due tomorrow specifically
            due_tomorrow = NotificationService.check_due_soon_tasks(tasks, 1)
            # Filter out tasks that are due today
            due_tomorrow = [t for t in due_tomorrow if t.due_date.date() != datetime.now().date()]
            if due_tomorrow:
                summary.append(f"🟠 {len(due_tomorrow)} task(s) due tomorrow")

        if not summary:
            return "✅ No urgent tasks"

        return ", ".join(summary)