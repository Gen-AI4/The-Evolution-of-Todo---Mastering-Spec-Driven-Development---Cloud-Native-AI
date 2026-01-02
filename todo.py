#!/usr/bin/env python3
"""
Console-based todo application that allows users to add, list, complete, update, and delete tasks.
The application maintains tasks in memory with an auto-incrementing ID system and provides
a command-line interface for user interaction.
"""
from enum import Enum
from datetime import datetime
from typing import List, Optional
import colorama
from colorama import Fore, Style
from tabulate import tabulate


class Priority(Enum):
    """
    Represents the priority level of a task.
    """
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

class Task:
    """
    Represents a single todo item with id, title, and completed attributes.
    """
    def __init__(self, task_id, title, completed=False, priority=None, tags=None, due_date=None,
                 created_at=None, completed_at=None):
        """
        Initialize a Task object.

        Args:
            task_id (int): Unique identifier for the task (auto-incrementing)
            title (str): The content of the todo item (non-empty string)
            completed (bool): Whether the task is completed (default: False)
            priority (Priority): Priority level of the task (default: MEDIUM)
            tags (List[str]): List of tags for the task (default: empty list)
            due_date (datetime): Optional due date for the task
            created_at (datetime): Timestamp when task was created (default: now)
            completed_at (datetime): Timestamp when task was completed (default: None)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("task_id must be a positive integer")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title must be a non-empty string")
        if not isinstance(completed, bool):
            raise ValueError("completed must be a boolean")
        if priority is not None and not isinstance(priority, Priority):
            raise ValueError("priority must be a Priority enum value")
        if tags is not None and not isinstance(tags, list):
            raise ValueError("tags must be a list")
        if due_date is not None and not isinstance(due_date, datetime):
            raise ValueError("due_date must be a datetime object")
        if created_at is not None and not isinstance(created_at, datetime):
            raise ValueError("created_at must be a datetime object")
        if completed_at is not None and not isinstance(completed_at, datetime):
            raise ValueError("completed_at must be a datetime object")

        self.id = task_id
        self.title = title.strip()
        self.completed = completed
        self.priority = priority or Priority.MEDIUM
        self.tags = tags or []
        self.due_date = due_date
        self.created_at = created_at or datetime.now()
        self.completed_at = completed_at

    def __str__(self):
        """
        String representation of the task in the format "[ ] ID. Title" or "[x] ID. Title"
        """
        status = "x" if self.completed else " "
        return f"[{status}] {self.id}. {self.title} (Priority: {self.priority.value}, Tags: {', '.join(self.tags) if self.tags else 'none'})"


class TodoApp:
    """
    Manages in-memory task storage and provides CLI interface functionality.
    """
    def __init__(self):
        """
        Initialize the TodoApp with an empty task list and next ID counter.
        """
        self.tasks = []
        self.next_id = 1
        # Initialize colorama for cross-platform color support
        colorama.init()

    def parse_add_command_args(self, command_string):
        """
        Parse command string for add command arguments.

        Args:
            command_string (str): The full command string after 'add'

        Returns:
            tuple: (title, priority, tags, due_date) where title is the task title
                   and the others are optional parameters
        """
        # Split the command into parts
        parts = command_string.split()
        title_parts = []
        priority = None
        tags = []
        due_date = None

        i = 0
        while i < len(parts):
            part = parts[i]

            if part in ['--priority', '-p'] and i + 1 < len(parts):
                priority_str = parts[i + 1].lower()
                try:
                    priority = Priority(priority_str)
                except ValueError:
                    raise ValueError(f"Invalid priority: {priority_str}. Must be one of: high, medium, low")
                i += 2  # Skip both the flag and its value
                continue
            elif part in ['--tag', '-t'] and i + 1 < len(parts):
                tag = parts[i + 1]
                tags.append(tag)
                i += 2  # Skip both the flag and its value
                continue
            elif part in ['--due-date', '-d'] and i + 1 < len(parts):
                date_str = parts[i + 1]
                try:
                    # Parse date in YYYY-MM-DD format
                    due_date = datetime.strptime(date_str, "%Y-%m-%d")
                except ValueError:
                    raise ValueError(f"Invalid date format: {date_str}. Use YYYY-MM-DD format")
                i += 2  # Skip both the flag and its value
                continue
            else:
                # This is part of the title
                title_parts.append(part)
                i += 1

        title = ' '.join(title_parts)
        return title.strip(), priority, tags, due_date

    def add_task(self, title, completed=False, priority=None, tags=None, due_date=None):
        """
        Add a new task with auto-incrementing ID and return the created task.
        Maintains backward compatibility with existing function signature.

        Args:
            title (str): The title of the task to add
            completed (bool): Whether the task is completed (default: False)
            priority (Priority): Priority level of the task (default: MEDIUM)
            tags (List[str]): List of tags for the task (default: empty list)
            due_date (datetime): Optional due date for the task

        Returns:
            Task: The created task object
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title cannot be empty")
        if not isinstance(completed, bool):
            raise ValueError("completed must be a boolean")
        if priority is not None and not isinstance(priority, Priority):
            raise ValueError("priority must be a Priority enum value")
        if tags is not None and not isinstance(tags, list):
            raise ValueError("tags must be a list")

        task = Task(self.next_id, title.strip(), completed=completed, priority=priority, tags=tags or [], due_date=due_date)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def list_tasks(self):
        """
        Return a list of all tasks.

        Returns:
            list: List of Task objects
        """
        return self.tasks

    def get_task_by_id(self, task_id):
        """
        Find and return a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Task: The task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def search_tasks(self, search_term):
        """
        Search tasks by keyword in title (case-insensitive).

        Args:
            search_term (str): The keyword to search for

        Returns:
            list: List of Task objects that match the search term
        """
        if not search_term:
            return self.tasks

        search_term_lower = search_term.lower()
        matching_tasks = []

        for task in self.tasks:
            if search_term_lower in task.title.lower():
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, status=None, priority=None, tags=None, due_date=None):
        """
        Filter tasks by various criteria.

        Args:
            status (str): Filter by status ('pending', 'completed', or None for all)
            priority (Priority): Filter by priority (Priority enum or None for all)
            tags (list): Filter by tags (list of tags or None for all)
            due_date (datetime): Filter by due date (datetime or None for all)

        Returns:
            list: List of Task objects that match the filter criteria
        """
        filtered_tasks = self.tasks

        # Filter by status
        if status is not None:
            if status.lower() == 'pending':
                filtered_tasks = [task for task in filtered_tasks if not task.completed]
            elif status.lower() == 'completed':
                filtered_tasks = [task for task in filtered_tasks if task.completed]

        # Filter by priority
        if priority is not None:
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]

        # Filter by tags
        if tags is not None and isinstance(tags, list):
            # Find tasks that have any of the specified tags
            filtered_tasks = [task for task in filtered_tasks if any(tag in task.tags for tag in tags)]

        # Filter by due date
        if due_date is not None:
            filtered_tasks = [task for task in filtered_tasks if task.due_date and task.due_date.date() == due_date.date()]

        return filtered_tasks

    def complete_task(self, task_id):
        """
        Mark a task as completed by its ID.

        Args:
            task_id (int): The ID of the task to mark as completed

        Returns:
            bool: True if task was found and marked as completed, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def parse_list_command_args(self, command_string):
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
            'sort_method': None,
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
                try:
                    args['priority'] = Priority(priority_str)
                except ValueError:
                    raise ValueError(f"Invalid priority: {priority_str}. Must be one of: high, medium, low")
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
                if sort_method not in ['date', 'priority', 'alpha']:
                    raise ValueError(f"Invalid sort method: {sort_method}. Must be one of: date, priority, alpha")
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

    def sort_tasks(self, tasks, sort_method):
        """
        Sort tasks based on the specified method.

        Args:
            tasks (list): List of Task objects to sort
            sort_method (str): The method to use for sorting ('date', 'priority', 'alpha')

        Returns:
            list: Sorted list of Task objects
        """
        if sort_method == 'date':
            return self.sort_tasks_by_date(tasks)
        elif sort_method == 'priority':
            return self.sort_tasks_by_priority(tasks)
        elif sort_method == 'alpha':
            return self.sort_tasks_by_alpha(tasks)
        else:
            # Default to alpha sort if invalid method
            return self.sort_tasks_by_alpha(tasks)

    def sort_tasks_by_date(self, tasks):
        """
        Sort tasks by due date (ascending, with tasks without due date at the end).

        Args:
            tasks (list): List of Task objects to sort

        Returns:
            list: Sorted list of Task objects
        """
        def sort_key(task):
            # Tasks without due dates get a high date value (sorted to end)
            if task.due_date is None:
                from datetime import datetime, timedelta
                return datetime.max
            return task.due_date

        return sorted(tasks, key=sort_key)

    def sort_tasks_by_priority(self, tasks):
        """
        Sort tasks by priority (High > Medium > Low).

        Args:
            tasks (list): List of Task objects to sort

        Returns:
            list: Sorted list of Task objects
        """
        # Define priority order: HIGH > MEDIUM > LOW
        priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}

        def sort_key(task):
            return priority_order[task.priority]

        return sorted(tasks, key=sort_key)

    def sort_tasks_by_alpha(self, tasks):
        """
        Sort tasks alphabetically by title.

        Args:
            tasks (list): List of Task objects to sort

        Returns:
            list: Sorted list of Task objects
        """
        return sorted(tasks, key=lambda task: task.title.lower())

    def get_priority_color(self, priority):
        """
        Get the color code for a given priority level.

        Args:
            priority (Priority): The priority level

        Returns:
            str: The color code for the priority
        """
        color_map = {
            Priority.HIGH: Fore.RED,
            Priority.MEDIUM: Fore.YELLOW,
            Priority.LOW: Fore.GREEN
        }
        return color_map.get(priority, Fore.WHITE)

    def create_enhanced_display(self, tasks):
        """
        Create an enhanced display using ASCII tables and color coding.

        Args:
            tasks (list): List of Task objects to display

        Returns:
            str: Formatted table string
        """
        if not tasks:
            return "No tasks found."

        # Prepare table data
        table_data = []
        for task in tasks:
            status = "✓" if task.completed else "○"
            priority_color = self.get_priority_color(task.priority)
            colored_priority = f"{priority_color}{task.priority.value}{Style.RESET_ALL}"
            status_text = f"{Fore.GREEN}{status}{Style.RESET_ALL}" if task.completed else f"{Fore.YELLOW}{status}{Style.RESET_ALL}"

            due_date_str = task.due_date.strftime('%Y-%m-%d') if task.due_date else 'None'

            table_data.append([
                task.id,
                task.title,
                colored_priority,
                status_text,
                ', '.join(task.tags) if task.tags else 'None',
                due_date_str
            ])

        # Create and return the table
        headers = ["ID", "Title", "Priority", "Status", "Tags", "Due Date"]
        return tabulate(table_data, headers=headers, tablefmt="grid")

    def update_task(self, task_id, new_title):
        """
        Update a task's title by its ID.

        Args:
            task_id (int): The ID of the task to update
            new_title (str): The new title for the task

        Returns:
            bool: True if task was found and updated, False otherwise
        """
        if not isinstance(new_title, str) or not new_title.strip():
            raise ValueError("Task title cannot be empty")

        task = self.get_task_by_id(task_id)
        if task:
            task.title = new_title.strip()
            return True
        return False

    def delete_task(self, task_id):
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def run(self):
        """
        Main application loop that accepts user commands.
        """
        print("Todo Application - Type 'help' for available commands or 'exit' to quit")

        while True:
            try:
                user_input = input("> ").strip()

                if not user_input:
                    continue

                # Parse the command and arguments (case-insensitive)
                parts = user_input.split(" ", 1)
                command = parts[0].lower()

                if command == "exit":
                    print("Goodbye!")
                    break
                elif command == "help":
                    self.show_help()
                elif command == "list":
                    # Pass the full parts to handle potential arguments
                    self.handle_list_command(parts)
                elif command == "add":
                    self.handle_add_command(parts)
                elif command == "complete":
                    self.handle_complete_command(parts)
                elif command == "update":
                    self.handle_update_command(parts)
                elif command == "delete":
                    self.handle_delete_command(parts)
                else:
                    print(f"Unknown command: {command}. Type 'help' for available commands.")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

    def handle_add_command(self, parts):
        """
        Handle the 'add' command to add a new task.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print("Error: Missing task title. Usage: add <task title>")
            return

        try:
            title, priority, tags, due_date = self.parse_add_command_args(parts[1])
            task = self.add_task(title, priority=priority, tags=tags, due_date=due_date)
            print(f"Task added: {task.id} {task.title}")
            if task.priority:
                print(f"  Priority: {task.priority.value}")
            if task.tags:
                print(f"  Tags: {', '.join(task.tags)}")
            if task.due_date:
                print(f"  Due Date: {task.due_date.strftime('%Y-%m-%d')}")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_list_command(self, parts=None):
        """
        Handle the 'list' command to display all tasks with optional filtering and sorting.
        """
        try:
            # If parts is provided (from command line), parse arguments
            if parts and len(parts) > 1:
                args = self.parse_list_command_args(parts[1])
            else:
                # Default behavior - show all pending tasks
                args = {
                    'status': None,
                    'priority': None,
                    'tags': [],
                    'search_term': None,
                    'sort_method': None,
                    'show_all': False
                }

            # Apply search first
            if args['search_term']:
                tasks = self.search_tasks(args['search_term'])
            else:
                tasks = self.list_tasks()

            # Apply filters
            # If --all is not specified, filter out completed tasks by default
            status_filter = args['status']
            if not args['show_all'] and not args['status']:
                status_filter = 'pending'

            tasks = self.filter_tasks(
                status=status_filter,
                priority=args['priority'],
                tags=args['tags'] if args['tags'] else None
            )

            # Apply sorting if specified
            if args['sort_method']:
                tasks = self.sort_tasks(tasks, args['sort_method'])

            # Display tasks using enhanced display with ASCII tables and color coding
            print(self.create_enhanced_display(tasks))

        except ValueError as e:
            print(f"Error: {e}")

    def handle_complete_command(self, parts):
        """
        Handle the 'complete' command to mark a task as completed.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print("Error: Missing task ID. Usage: complete <id>")
            return

        try:
            task_id = int(parts[1])
            if self.complete_task(task_id):
                print(f"Task {task_id} marked as completed.")
            else:
                print(f"Error: Task ID {task_id} not found")
        except ValueError:
            print("Error: Invalid task ID. Usage: complete <id>")

    def handle_update_command(self, parts):
        """
        Handle the 'update' command to update a task's title.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print("Error: Missing task ID and new title. Usage: update <id> <new title>")
            return

        try:
            # Split the arguments to separate ID and new title
            args = parts[1].split(" ", 1)
            if len(args) < 2:
                print("Error: Missing new title. Usage: update <id> <new title>")
                return

            task_id = int(args[0])
            new_title = args[1]

            if self.update_task(task_id, new_title):
                print(f"Task {task_id} updated.")
            else:
                print(f"Error: Task ID {task_id} not found")
        except ValueError:
            print("Error: Invalid task ID. Usage: update <id> <new title>")

    def handle_delete_command(self, parts):
        """
        Handle the 'delete' command to delete a task.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print("Error: Missing task ID. Usage: delete <id>")
            return

        try:
            task_id = int(parts[1])
            if self.delete_task(task_id):
                print(f"Task {task_id} deleted.")
            else:
                print(f"Error: Task ID {task_id} not found")
        except ValueError:
            print("Error: Invalid task ID. Usage: delete <id>")

    def show_help(self):
        """
        Display help information with available commands.
        """
        help_text = """
Available commands:
  add <task title> [OPTIONS]     - Add a new task
    Options:
      --priority, -p <level>     - Set priority level (high|medium|low)
      --tag, -t <tag>           - Add tag to task (can be used multiple times)
      --due-date, -d <YYYY-MM-DD> - Set due date for task
  list [OPTIONS]                - List all tasks
    Options:
      --status <status>         - Filter by status (pending|completed)
      --priority <level>        - Filter by priority (high|medium|low)
      --tag <tag>              - Filter by tag
      --search <term>          - Search by keyword (case-insensitive)
      --sort <method>          - Sort by method (date|priority|alpha)
      --all                    - Show all tasks (including completed)
  complete <id>                 - Mark task as completed
  update <id> <title>           - Update task title
  delete <id>                   - Delete a task
  help                          - Show this help message
  exit                          - Exit the application
        """
        print(help_text.strip())


def main():
    """
    Main function to run the Todo application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()