# Feature Specification: Phase I - The Kernel

**Feature Branch**: `001-kernel-todo-app`
**Created**: 2025-12-27
**Status**: Draft
**Input**: User description: "# Specification: Phase I - The Kernel
**Project:** The Evolution of Todo
**Phase:** I (In-Memory Console App)
**Reference:** `sp.constitution` (Section 2: Phase I)

---

## 1. Architectural Overview
This phase requires a console application that runs in the terminal.
* **State Management:** An in-memory list of tasks. Data is lost when the app exits.
* **Interface:** A Command Line Interface (CLI) that accepts user commands.

## 2. Data Model
Define a Task object with the following attributes:
* `id`: Integer (Auto-incrementing, starting at 1).
* `title`: String (The content of the todo item).
* `completed`: Boolean (Default: `False`).

## 3. Functional Requirements (Basic Tier)
The application must support the following commands. Input is case-insensitive regarding the command keyword.

### 3.1 Add Task
* **Command:** `add <task title>`
* **Logic:** Create a new Task, assign an ID, add to list.
* **Output:** Print "Task added: [ID] <Title>"

### 3.2 List Tasks
* **Command:** `list`
* **Logic:** Iterate through all tasks.
* **Output:** Display format: `[x] 1. Buy Milk` or `[ ] 2. Walk Dog`.
    * Use `[x]` for completed and `[ ]` for incomplete.
    * If list is empty, print "No tasks found."

### 3.3 Complete Task
* **Command:** `complete <id>`
* **Logic:** Find task by ID. Set `completed` to `True`.
* **Output:** Print "Task <ID> marked as completed."
* **Error Handling:** If ID not found, print "Error: Task ID not found."

### 3.4 Update Task
* **Command:** `update <id> <new title>`
* **Logic:** Find task by ID. Update `title` to new value. Keep status unchanged.
* **Output:** Print "Task <ID> updated."
* **Error Handling:** If ID not found, print "Error: Task ID not found."

### 3.5 Delete Task
* **Command:** `delete <id>`
* **Logic:** Remove the task with the corresponding ID from the list.
* **Output:** Print "Task <ID> deleted."
* **Error Handling:** If ID not found, print "Error: Task ID not found."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add and View Tasks (Priority: P1)

A user wants to add tasks to their todo list and see them displayed in the console application. They can run the Python application, enter commands to add tasks, and list them to see their todo items.

**Why this priority**: This is the core functionality of a todo app - without the ability to add and view tasks, the app has no value.

**Independent Test**: Can be fully tested by running the app, adding a task with the "add" command, and listing tasks to see the added item displayed.

**Acceptance Scenarios**:

1. **Given** user starts the todo app, **When** user enters "add Buy groceries", **Then** the app shows "Task added: 1 Buy groceries"
2. **Given** user has added a task, **When** user enters "list", **Then** the app displays the task in the format "[ ] 1. Buy groceries"

---

### User Story 2 - Complete Tasks (Priority: P2)

A user wants to mark tasks as completed to track their progress. They can use the complete command with a task ID to mark tasks as done.

**Why this priority**: Completing tasks is a fundamental feature that allows users to track their progress and feel accomplished.

**Independent Test**: Can be fully tested by adding a task, completing it with the "complete" command, and then listing to see it marked as completed.

**Acceptance Scenarios**:

1. **Given** user has an incomplete task with ID 1, **When** user enters "complete 1", **Then** the app shows "Task 1 marked as completed."
2. **Given** user has completed a task, **When** user enters "list", **Then** the app displays the task with "[x]" instead of "[ ]"

---

### User Story 3 - Update and Delete Tasks (Priority: P3)

A user wants to modify or remove tasks when their plans change. They can update the title of a task or delete it entirely.

**Why this priority**: These are important quality-of-life features that allow users to maintain their todo list as their needs change.

**Independent Test**: Can be fully tested by adding a task, updating its title or deleting it, and then listing tasks to confirm the change.

**Acceptance Scenarios**:

1. **Given** user has a task with ID 1, **When** user enters "update 1 New title", **Then** the app shows "Task 1 updated."
2. **Given** user has a task with ID 1, **When** user enters "delete 1", **Then** the app shows "Task 1 deleted."

---

### Edge Cases

- What happens when user tries to complete/update/delete a task that doesn't exist?
- How does the system handle special characters in task titles?
- What happens when the task list is empty and user tries to list tasks?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a command-line interface that accepts user commands in the format "command [arguments]"
- **FR-002**: System MUST store tasks in memory as objects with id, title, and completed status attributes
- **FR-003**: Users MUST be able to add tasks with the "add" command followed by the task title
- **FR-004**: System MUST auto-assign sequential IDs starting from 1 for new tasks
- **FR-005**: System MUST display tasks with the format "[ ] ID. Title" for incomplete tasks and "[x] ID. Title" for completed tasks
- **FR-006**: Users MUST be able to mark tasks as completed using the "complete <id>" command
- **FR-007**: Users MUST be able to update task titles using the "update <id> <new title>" command
- **FR-008**: Users MUST be able to delete tasks using the "delete <id>" command
- **FR-009**: System MUST handle case-insensitive commands
- **FR-010**: System MUST provide appropriate error messages when invalid task IDs are used

### Key Entities *(include if feature involves data)*

- **Task**: Represents a single todo item with id (integer, auto-incrementing), title (string), and completed (boolean) attributes
- **TaskList**: Collection of Task objects stored in memory during application runtime

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully add, list, complete, update, and delete tasks using the command-line interface
- **SC-002**: All basic todo functionality (add, list, complete, update, delete) executes without errors 100% of the time
- **SC-003**: New users can understand and use all core features after reading the command examples
- **SC-004**: Error handling works correctly, providing clear feedback when invalid commands or IDs are used