#!/usr/bin/env python3
"""
Main CLI entry point for the Todo application with advanced features.
"""
import sys
from typing import List
from datetime import datetime
from src.models.task import Task, TaskStatus
from src.models.recurrence import RecurrencePattern
from src.cli.commands.add import AddCommand
from src.cli.commands.list import ListCommand
from src.cli.commands.complete import CompleteCommand
from src.cli.commands.notify import NotifyCommand


class TaskManager:
    """
    Manages in-memory task storage and provides CLI interface functionality.
    """
    def __init__(self):
        """
        Initialize the TaskManager with an empty task list and next ID counter.
        """
        self.tasks = []
        self.next_id = 1

    def get_next_id(self):
        """
        Get the next available task ID.

        Returns:
            int: The next available task ID
        """
        return self.next_id

    def add_task(self, task: Task) -> Task:
        """
        Add a new task and return the added task.

        Args:
            task (Task): The task to add

        Returns:
            Task: The added task with updated ID
        """
        self.tasks.append(task)
        self.next_id = max(self.next_id, task.id) + 1
        return task

    def list_tasks(self) -> List[Task]:
        """
        Return a list of all tasks.

        Returns:
            List[Task]: List of Task objects
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Task:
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

    def update_task(self, task: Task):
        """
        Update an existing task.

        Args:
            task (Task): The task to update
        """
        for i, existing_task in enumerate(self.tasks):
            if existing_task.id == task.id:
                self.tasks[i] = task
                break

    def delete_task(self, task_id: int) -> bool:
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


class TodoCLI:
    """
    Main CLI application class that handles user commands.
    """
    def __init__(self):
        """
        Initialize the TodoCLI with a task manager and command handlers.
        """
        self.task_manager = TaskManager()
        self.add_command = AddCommand(self.task_manager)
        self.list_command = ListCommand(self.task_manager)
        self.complete_command = CompleteCommand(self.task_manager)
        self.notify_command = NotifyCommand(self.task_manager)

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
                    command_args = parts[1] if len(parts) > 1 else ""
                    result = self.list_command.execute(command_args)
                    print(result)
                elif command == "add":
                    if len(parts) < 2:
                        print("Error: Missing task title. Usage: add <task title>")
                        continue
                    result = self.add_command.execute(parts[1])
                    print(result)
                elif command == "complete":
                    if len(parts) < 2:
                        print("Error: Missing task ID. Usage: complete <id>")
                        continue
                    result = self.complete_command.execute(parts[1])
                    print(result)
                elif command == "notify":
                    result = self.notify_command.execute()
                    print(result)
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

    def show_help(self):
        """
        Display help information with available commands.
        """
        help_text = """
Available commands:
  add <task title> [OPTIONS]     - Add a new task
    Options:
      --due <date>              - Set due date using natural language (e.g., "tomorrow", "next Friday")
      --recur <frequency>       - Set recurrence frequency (daily|weekly|monthly|yearly)
      --priority, -p <level>    - Set priority level (high|medium|low)
      --tag, -t <tag>          - Add tag to task (can be used multiple times)
  list [OPTIONS]                - List all tasks
    Options:
      --status <status>         - Filter by status (pending|completed)
      --priority <level>        - Filter by priority (high|medium|low)
      --tag <tag>              - Filter by tag
      --search <term>          - Search by keyword (case-insensitive)
      --sort <method>          - Sort by method (date|priority|alpha|urgency)
      --all                    - Show all tasks (including completed)
  complete <id>                 - Mark task as completed
  notify                        - Show summary of urgent tasks
  help                          - Show this help message
  exit                          - Exit the application
        """
        print(help_text.strip())


def main():
    """
    Main function to run the Todo application.
    """
    app = TodoCLI()
    app.run()


if __name__ == "__main__":
    main()