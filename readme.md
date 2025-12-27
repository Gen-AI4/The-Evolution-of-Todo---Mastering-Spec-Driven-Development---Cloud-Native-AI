● Todo Application

  A console-based todo application written in Python that allows users to manage their tasks through a command-line interface. The application maintains tasks in memory with an auto-incrementing ID system.

  Features

  - Add new tasks with auto-incrementing IDs
  - List all tasks with completion status
  - Mark tasks as completed
  - Update existing task titles
  - Delete tasks
  - Case-insensitive command processing
  - Comprehensive error handling
  - In-memory storage (tasks are lost when the application exits)

  Requirements

  - Python 3.10 or higher
  - No external dependencies (uses only built-in Python libraries)

  Installation

  1. Clone or download the repository
  2. Ensure you have Python 3.10+ installed
  3. The application is ready to use (no installation required)

  Usage

  Run the application using Python:

  python todo.py

  The application will start and display a prompt where you can enter commands.

  Available Commands

  - add <task title> - Add a new task
    - Example: add Buy groceries
  - list - List all tasks
    - Displays tasks in format [ ] ID. Title (incomplete) or [x] ID. Title (completed)
  - complete <id> - Mark a task as completed
    - Example: complete 1
  - update <id> <new title> - Update a task's title
    - Example: update 1 Buy food instead
  - delete <id> - Delete a task
    - Example: delete 1
  - help - Show help information with available commands
  - exit - Exit the application

  Command Examples

  > add Buy milk
  Task added: 1 Buy milk

  > add Walk the dog
  Task added: 2 Walk the dog

  > list
  [ ] 1. Buy milk
  [ ] 2. Walk the dog

  > complete 1
  Task 1 marked as completed.

  > list
  [x] 1. Buy milk
  [ ] 2. Walk the dog

  > update 2 Walk the cat instead
  Task 2 updated.

  > list
  [x] 1. Buy milk
  [ ] 2. Walk the cat instead

  > delete 1
  Task 1 deleted.

  > list
  [ ] 2. Walk the cat instead

  Project Structure

  todo.py              # Main application file with CLI interface
  .gitignore          # Git ignore file for Python project
  specs/              # Specification files
  └── 001-kernel-todo-app/
      ├── spec.md     # Feature specification
      ├── plan.md     # Implementation plan
      ├── tasks.md    # Implementation tasks
      └── ...         # Other specification files

  Architecture

  The application consists of two main classes:

  - Task: Represents a single todo item with id, title, and completed status
  - TodoApp: Manages the collection of tasks and provides the CLI interface

  Tasks are stored in-memory using a simple list structure. IDs are auto-incremented starting from 1.

  Error Handling

  The application provides appropriate error messages when:
  - Invalid task IDs are used
  - Empty task titles are provided
  - Commands are used incorrectly
  - Tasks are not found

  Performance

  The application is designed to provide sub-millisecond response times for all operations.

  License

  This project is open source and available under the MIT License (see LICENSE file).

  Contributing

  Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.