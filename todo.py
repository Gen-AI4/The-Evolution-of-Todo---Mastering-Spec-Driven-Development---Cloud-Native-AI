#!/usr/bin/env python3
"""
Console-based todo application that allows users to add, list, complete, update, and delete tasks.
The application maintains tasks in memory with an auto-incrementing ID system and provides
a command-line interface for user interaction.
"""
import sys
import os

# Add the project root to the path to import styling
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.styling.api import (
    heading, success, warning, error, info,
    metadata, command, log, prompt, separator
)

class Task:
    """
    Represents a single todo item with id, title, and completed attributes.
    """
    def __init__(self, task_id, title, completed=False):
        """
        Initialize a Task object.

        Args:
            task_id (int): Unique identifier for the task (auto-incrementing)
            title (str): The content of the todo item (non-empty string)
            completed (bool): Whether the task is completed (default: False)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("task_id must be a positive integer")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title must be a non-empty string")
        if not isinstance(completed, bool):
            raise ValueError("completed must be a boolean")

        self.id = task_id
        self.title = title.strip()
        self.completed = completed

    def __str__(self):
        """
        String representation of the task in the format "[ ] ID. Title" or "[x] ID. Title"
        """
        status = "x" if self.completed else " "
        status_text = f"[{status}] {self.id}. {self.title}"
        # Style completed tasks differently
        if self.completed:
            return success(status_text)
        else:
            return status_text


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

    def add_task(self, title):
        """
        Add a new task with auto-incrementing ID and return the created task.

        Args:
            title (str): The title of the task to add

        Returns:
            Task: The created task object
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(self.next_id, title.strip())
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
        print(heading("Todo Application - Type 'help' for available commands or 'exit' to quit"))

        while True:
            try:
                user_input = input("> ").strip()

                if not user_input:
                    continue

                # Parse the command and arguments (case-insensitive)
                parts = user_input.split(" ", 1)
                command = parts[0].lower()

                if command == "exit":
                    print(info("Goodbye!"))
                    break
                elif command == "help":
                    self.show_help()
                elif command == "list":
                    self.handle_list_command()
                elif command == "add":
                    self.handle_add_command(parts)
                elif command == "complete":
                    self.handle_complete_command(parts)
                elif command == "update":
                    self.handle_update_command(parts)
                elif command == "delete":
                    self.handle_delete_command(parts)
                else:
                    print(error(f"Unknown command: {command}. Type 'help' for available commands."))

            except KeyboardInterrupt:
                print("\n" + info("Goodbye!"))
                break
            except EOFError:
                print("\n" + info("Goodbye!"))
                break

    def handle_add_command(self, parts):
        """
        Handle the 'add' command to add a new task.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print(error("Error: Missing task title. Usage: add <task title>"))
            return

        try:
            title = parts[1]
            task = self.add_task(title)
            print(success(f"Task added: {task.id} {task.title}"))
        except ValueError as e:
            print(error(f"Error: {e}"))

    def handle_list_command(self):
        """
        Handle the 'list' command to display all tasks.
        """
        tasks = self.list_tasks()
        if not tasks:
            print(info("No tasks found."))
        else:
            print(heading("Current Tasks:"))
            for task in tasks:
                print(task)

    def handle_complete_command(self, parts):
        """
        Handle the 'complete' command to mark a task as completed.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print(error("Error: Missing task ID. Usage: complete <id>"))
            return

        try:
            task_id = int(parts[1])
            if self.complete_task(task_id):
                print(success(f"Task {task_id} marked as completed."))
            else:
                print(error(f"Error: Task ID {task_id} not found"))
        except ValueError:
            print(error("Error: Invalid task ID. Usage: complete <id>"))

    def handle_update_command(self, parts):
        """
        Handle the 'update' command to update a task's title.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print(error("Error: Missing task ID and new title. Usage: update <id> <new title>"))
            return

        try:
            # Split the arguments to separate ID and new title
            args = parts[1].split(" ", 1)
            if len(args) < 2:
                print(error("Error: Missing new title. Usage: update <id> <new title>"))
                return

            task_id = int(args[0])
            new_title = args[1]

            if self.update_task(task_id, new_title):
                print(success(f"Task {task_id} updated."))
            else:
                print(error(f"Error: Task ID {task_id} not found"))
        except ValueError:
            print(error("Error: Invalid task ID. Usage: update <id> <new title>"))

    def handle_delete_command(self, parts):
        """
        Handle the 'delete' command to delete a task.

        Args:
            parts (list): List containing the command and its arguments
        """
        if len(parts) < 2:
            print(error("Error: Missing task ID. Usage: delete <id>"))
            return

        try:
            task_id = int(parts[1])
            if self.delete_task(task_id):
                print(success(f"Task {task_id} deleted."))
            else:
                print(error(f"Error: Task ID {task_id} not found"))
        except ValueError:
            print(error("Error: Invalid task ID. Usage: delete <id>"))

    def show_help(self):
        """
        Display help information with available commands.
        """
        help_text = f"""
{heading("Available commands:")}
  {command("add <task title>")}     - {info("Add a new task")}
  {command("list")}                 - {info("List all tasks")}
  {command("complete <id>")}        - {info("Mark task as completed")}
  {command("update <id> <title>")}  - {info("Update task title")}
  {command("delete <id>")}          - {info("Delete a task")}
  {command("help")}                 - {info("Show this help message")}
  {command("exit")}                 - {info("Exit the application")}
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