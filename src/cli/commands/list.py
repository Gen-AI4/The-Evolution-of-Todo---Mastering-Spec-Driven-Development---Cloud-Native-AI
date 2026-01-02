from datetime import datetime
from typing import List, Optional, Dict
from colorama import Fore, Style
from tabulate import tabulate
from src.models.task import Task, TaskStatus


class ListCommand:
    """
    Command for listing tasks with due date indicators and sorting.
    """

    def __init__(self, task_manager):
        """
        Initialize the ListCommand with a task manager.

        Args:
            task_manager: The task manager to use for listing tasks
        """
        self.task_manager = task_manager

    def parse_args(self, command_string: str) -> Dict:
        """
        Parse command string for list command arguments.

        Args:
            command_string (str): The full command string after 'list'

        Returns:
            dict: Dictionary containing parsed arguments
        """
        args = {
            'status': None,
            'priority': None,
            'tags': [],
            'search_term': None,
            'sort_method': 'date',  # Default to date sorting
            'show_all': False
        }

        if not command_string.strip():
            return args

        parts = command_string.split()
        i = 0
        while i < len(parts):
            part = parts[i]

            if part == '--status' and i + 1 < len(parts):
                args['status'] = parts[i + 1].lower()
                i += 2
                continue
            elif part == '--priority' and i + 1 < len(parts):
                priority_str = parts[i + 1].lower()
                if priority_str not in ['high', 'medium', 'low']:
                    raise ValueError(f"Invalid priority: {priority_str}. Must be one of: high, medium, low")
                args['priority'] = priority_str
                i += 2
                continue
            elif part == '--tag' and i + 1 < len(parts):
                args['tags'].append(parts[i + 1])
                i += 2
                continue
            elif part == '--search' and i + 1 < len(parts):
                args['search_term'] = parts[i + 1]
                i += 2
                continue
            elif part == '--sort' and i + 1 < len(parts):
                sort_method = parts[i + 1].lower()
                if sort_method not in ['date', 'priority', 'alpha', 'urgency']:
                    raise ValueError(f"Invalid sort method: {sort_method}. Must be one of: date, priority, alpha, urgency")
                args['sort_method'] = sort_method
                i += 2
                continue
            elif part == '--all':
                args['show_all'] = True
                i += 1
                continue
            else:
                raise ValueError(f"Unknown argument: {part}")

        return args

    def execute(self, command_string: str = ""):
        """
        Execute the list command with the given arguments.

        Args:
            command_string (str): The full command string after 'list'

        Returns:
            str: Result message with formatted task list
        """
        try:
            # Parse arguments
            args = self.parse_args(command_string)

            # Get all tasks
            tasks = self.task_manager.list_tasks()

            # Apply search filter if specified
            if args['search_term']:
                tasks = self._search_tasks(tasks, args['search_term'])

            # Apply status filter
            if not args['show_all'] and not args['status']:
                # Default to showing only pending tasks
                tasks = [task for task in tasks if task.status == TaskStatus.PENDING]
            elif args['status']:
                status_map = {
                    'pending': TaskStatus.PENDING,
                    'completed': TaskStatus.COMPLETED
                }
                target_status = status_map.get(args['status'])
                if target_status:
                    tasks = [task for task in tasks if task.status == target_status]

            # Apply priority filter
            if args['priority']:
                tasks = [task for task in tasks if task.priority == args['priority']]

            # Apply tags filter
            if args['tags']:
                tasks = [task for task in tasks if any(tag in task.tags for tag in args['tags'])]

            # Apply sorting
            tasks = self._apply_sorting(tasks, args['sort_method'])

            # Format and return the results
            return self._format_tasks(tasks)

        except ValueError as e:
            return f"Error: {e}"
        except Exception as e:
            return f"An unexpected error occurred: {e}"

    def _search_tasks(self, tasks: List[Task], search_term: str) -> List[Task]:
        """
        Search tasks by keyword in title.

        Args:
            tasks (List[Task]): List of tasks to search
            search_term (str): The keyword to search for

        Returns:
            List[Task]: List of tasks that match the search term
        """
        if not search_term:
            return tasks

        search_term_lower = search_term.lower()
        matching_tasks = []

        for task in tasks:
            if search_term_lower in task.title.lower():
                matching_tasks.append(task)

        return matching_tasks

    def _apply_sorting(self, tasks: List[Task], sort_method: str) -> List[Task]:
        """
        Apply sorting to the list of tasks.

        Args:
            tasks (List[Task]): List of tasks to sort
            sort_method (str): The method to use for sorting

        Returns:
            List[Task]: Sorted list of tasks
        """
        if sort_method == 'date':
            return self._sort_by_date(tasks)
        elif sort_method == 'priority':
            return self._sort_by_priority(tasks)
        elif sort_method == 'alpha':
            return self._sort_by_alpha(tasks)
        elif sort_method == 'urgency':
            return self._sort_by_urgency(tasks)
        else:
            # Default to date sort if invalid method
            return self._sort_by_date(tasks)

    def _sort_by_date(self, tasks: List[Task]) -> List[Task]:
        """
        Sort tasks by due date (ascending, with tasks without due date at the end).

        Args:
            tasks (List[Task]): List of tasks to sort

        Returns:
            List[Task]: Sorted list of tasks
        """
        def sort_key(task):
            # Tasks without due dates get a high date value (sorted to end)
            if task.due_date is None:
                from datetime import datetime, timezone
                # Create a timezone-aware datetime.max
                return datetime.max.replace(tzinfo=timezone.utc)
            return task.due_date

        return sorted(tasks, key=sort_key)

    def _sort_by_priority(self, tasks: List[Task]) -> List[Task]:
        """
        Sort tasks by priority (High > Medium > Low).

        Args:
            tasks (List[Task]): List of tasks to sort

        Returns:
            List[Task]: Sorted list of tasks
        """
        # Define priority order: HIGH > MEDIUM > LOW
        priority_order = {"high": 0, "medium": 1, "low": 2}

        def sort_key(task):
            return priority_order.get(task.priority, 1)  # Default to medium

        return sorted(tasks, key=sort_key)

    def _sort_by_alpha(self, tasks: List[Task]) -> List[Task]:
        """
        Sort tasks alphabetically by title.

        Args:
            tasks (List[Task]): List of tasks to sort

        Returns:
            List[Task]: Sorted list of tasks
        """
        return sorted(tasks, key=lambda task: task.title.lower())

    def _sort_by_urgency(self, tasks: List[Task]) -> List[Task]:
        """
        Sort tasks by urgency (overdue, due today, due soon, future, no due date).

        Args:
            tasks (List[Task]): List of tasks to sort

        Returns:
            List[Task]: Sorted list of tasks
        """
        def sort_key(task):
            if task.due_date is None:
                # Tasks without due dates go to the end
                return 4
            elif task.is_overdue():
                # Overdue tasks come first
                return 0
            elif task.is_due_today():
                # Tasks due today come second
                return 1
            elif task.is_due_soon(7):  # Due within a week
                # Tasks due soon come third
                return 2
            else:
                # Future tasks come last (but before no due date)
                return 3

        return sorted(tasks, key=sort_key)

    def _format_tasks(self, tasks: List[Task]) -> str:
        """
        Format a list of tasks for display with color coding.

        Args:
            tasks (List[Task]): List of tasks to format

        Returns:
            str: Formatted task list string
        """
        if not tasks:
            return "No tasks found."

        # Prepare table data
        table_data = []
        for task in tasks:
            status = "✓" if task.status == TaskStatus.COMPLETED else "○"
            priority_color = self._get_priority_color(task.priority)
            colored_priority = f"{priority_color}{task.priority}{Style.RESET_ALL}"
            status_color = Fore.GREEN if task.status == TaskStatus.COMPLETED else Fore.YELLOW
            status_text = f"{status_color}{status}{Style.RESET_ALL}"

            # Format due date with color coding based on urgency
            due_date_str = "None"
            if task.due_date:
                due_date_str = self._format_due_date_with_color(task)

            recurrence_str = task.recurrence_pattern.frequency.value if task.recurrence_pattern else "None"

            table_data.append([
                task.id,
                task.title,
                colored_priority,
                status_text,
                ', '.join(task.tags) if task.tags else 'None',
                due_date_str,
                recurrence_str
            ])

        # Create and return the table
        headers = ["ID", "Title", "Priority", "Status", "Tags", "Due Date", "Recurrence"]
        return tabulate(table_data, headers=headers, tablefmt="grid")

    def _get_priority_color(self, priority: str) -> str:
        """
        Get the color code for a given priority level.

        Args:
            priority (str): The priority level

        Returns:
            str: The color code for the priority
        """
        color_map = {
            "high": Fore.RED,
            "medium": Fore.YELLOW,
            "low": Fore.GREEN
        }
        return color_map.get(priority, Fore.WHITE)

    def _format_due_date_with_color(self, task: Task) -> str:
        """
        Format the due date with color coding based on urgency.

        Args:
            task (Task): The task with the due date

        Returns:
            str: Formatted due date string with color coding
        """
        if not task.due_date:
            return "None"

        from src.lib.date_parser import format_date_for_display

        # Determine the color based on urgency
        if task.is_overdue():
            color = Fore.RED
            status_text = "OVERDUE"
        elif task.is_due_today():
            color = Fore.YELLOW
            status_text = "TODAY"
        elif task.is_due_soon(1):  # Due within 1 day (tomorrow)
            color = Fore.ORANGE if hasattr(Fore, 'ORANGE') else Fore.LIGHTYELLOW_EX
            status_text = "TOMORROW"
        elif task.is_due_soon(7):  # Due within 7 days
            color = Fore.LIGHTYELLOW_EX if hasattr(Fore, 'LIGHTYELLOW_EX') else Fore.YELLOW
            status_text = "SOON"
        else:
            color = Fore.GREEN
            status_text = "FUTURE"

        formatted_date = format_date_for_display(task.due_date)
        return f"{color}{formatted_date} ({status_text}){Style.RESET_ALL}"