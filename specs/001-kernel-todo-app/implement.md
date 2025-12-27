# Technical Design: Phase I - The Kernel Implementation

**Feature**: 001-kernel-todo-app
**Date**: 2025-12-27
**Input**: spec.md, plan.md, tasks.md
**Output**: todo.py

## 1. Proposed Class Structure

### Task Class
```python
class Task:
    def __init__(self, id: int, title: str, completed: bool = False):
        """
        Initialize a Task object.

        Args:
            id (int): Auto-incrementing task identifier
            title (str): Task description/content
            completed (bool): Completion status (default: False)
        """
        pass

    def __str__(self) -> str:
        """
        String representation of the task for display.

        Returns:
            str: Formatted task string in format "[ ] ID. Title" or "[x] ID. Title"
        """
        pass

    def mark_completed(self) -> None:
        """
        Mark the task as completed.
        """
        pass

    def update_title(self, new_title: str) -> None:
        """
        Update the task title.

        Args:
            new_title (str): New title for the task
        """
        pass
```

### TodoApp Class
```python
class TodoApp:
    def __init__(self):
        """
        Initialize the Todo application with empty task list.
        """
        pass

    def add_task(self, title: str) -> int:
        """
        Add a new task to the list with auto-incremented ID.

        Args:
            title (str): Title of the new task

        Returns:
            int: ID of the newly created task
        """
        pass

    def list_tasks(self) -> None:
        """
        Display all tasks in the format "[ ] ID. Title" or "[x] ID. Title".
        If no tasks exist, print "No tasks found."
        """
        pass

    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as completed by ID.

        Args:
            task_id (int): ID of the task to complete

        Returns:
            bool: True if successful, False if task not found
        """
        pass

    def update_task(self, task_id: int, new_title: str) -> bool:
        """
        Update a task's title by ID.

        Args:
            task_id (int): ID of the task to update
            new_title (str): New title for the task

        Returns:
            bool: True if successful, False if task not found
        """
        pass

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if successful, False if task not found
        """
        pass

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: Next available task ID
        """
        pass

    def find_task_by_id(self, task_id: int) -> Task:
        """
        Find a task by its ID.

        Args:
            task_id (int): ID of the task to find

        Returns:
            Task: Task object if found, None otherwise
        """
        pass
```

## 2. Main Loop Logic

### Pseudocode for the main application loop:
```
1. Initialize TodoApp instance
2. Print welcome message
3. Start infinite loop:
   a. Print prompt ("> ")
   b. Read user input
   c. If input is empty, continue to next iteration
   d. Parse input into command and arguments:
      - Split input by spaces
      - Extract first word as command (convert to lowercase for case-insensitivity)
      - Remaining words as arguments
   e. Match command to functionality:
      - "add" + title: Call add_task() with remaining arguments as title
      - "list": Call list_tasks()
      - "complete" + id: Call complete_task() with id as integer
      - "update" + id + new_title: Call update_task() with id as integer and remaining as new title
      - "delete" + id: Call delete_task() with id as integer
      - "quit" or "exit": Break the loop
      - Default: Print "Unknown command. Available commands: add, list, complete, update, delete, quit"
   f. Handle exceptions and print appropriate error messages
   g. Continue to next iteration
4. Print goodbye message when loop exits
```

### Command parsing logic:
- Commands are case-insensitive (convert to lowercase before processing)
- Arguments are extracted after the command word
- Special handling for commands that expect specific argument counts:
  - add: expects at least 1 argument (the task title)
  - list: expects 0 arguments
  - complete: expects exactly 1 argument (task ID)
  - update: expects at least 2 arguments (task ID and new title)
  - delete: expects exactly 1 argument (task ID)

## 3. Data Persistence Strategy

### In-Memory Task Management:
- Use a Python list (`self.tasks: List[Task]`) to store Task objects in the TodoApp class
- Tasks are created with auto-incremented IDs starting from 1
- The ID sequence is maintained by tracking the highest used ID and incrementing for each new task
- All data is stored in the application's memory space and will be lost when the program exits
- No external storage mechanisms are used (aligns with Phase I requirements)
- The list maintains insertion order, which may be useful for future enhancements
- All task operations (CRUD) are performed on this in-memory list

### ID Management:
- Track the next available ID using a counter that increments with each new task
- When a task is deleted, don't reuse its ID to maintain consistency
- The ID sequence remains consistent throughout the application session

## 4. Error Handling Plan

### Python Exceptions to Catch:

#### For all commands requiring ID input (complete, update, delete):
- **ValueError**: When user provides a non-numeric ID where an integer is expected
  - Action: Print "Error: Task ID must be a number"
- **IndexError**: When user provides an ID that doesn't exist in the task list
  - Action: Print "Error: Task ID not found"
- **Exception handling structure**:
  ```python
  try:
      task_id = int(id_string)
      # Process command with task_id
  except ValueError:
      print("Error: Task ID must be a number")
  except IndexError:
      print("Error: Task ID not found")
  ```

#### For add command:
- **ValueError**: When no title is provided (empty title validation)
  - Action: Print "Error: Task title cannot be empty"
- **Exception handling structure**:
  ```python
  if not title.strip():
      print("Error: Task title cannot be empty")
  ```

#### For update command:
- **ValueError**: When no new title is provided after the ID
  - Action: Print "Error: New task title cannot be empty"
- **ValueError** (also): When ID is not a number
  - Action: Print "Error: Task ID must be a number"
- **IndexError**: When the provided ID doesn't exist
  - Action: Print "Error: Task ID not found"

#### For general command processing:
- **Exception**: Catch-all for unexpected errors
  - Action: Print "An unexpected error occurred: [error message]"
- **KeyboardInterrupt**: When user presses Ctrl+C
  - Action: Print goodbye message and exit gracefully

#### Error handling implementation pattern:
```python
def safe_execute_command(self, command_func, *args):
    """
    Safely execute a command function with appropriate error handling.

    Args:
        command_func: Function to execute
        *args: Arguments to pass to the function
    """
    try:
        return command_func(*args)
    except ValueError as e:
        print(f"Error: {str(e)}")
    except IndexError:
        print("Error: Task ID not found")
    except Exception as e:
        print(f"An unexpected error occurred: {str(e)}")
```

This error handling approach ensures that the application remains stable and provides helpful feedback to the user when invalid inputs are provided.