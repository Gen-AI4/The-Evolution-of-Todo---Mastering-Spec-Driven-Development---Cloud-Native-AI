# Data Model: Phase I - The Kernel

**Feature**: 001-kernel-todo-app
**Date**: 2025-12-27
**Status**: Complete

## Entities

### Task
Represents a single todo item with the following attributes:

- **id**: Integer (Auto-incrementing, starting at 1)
  - Type: int
  - Constraints: Positive integer, unique within the application session
  - Default: Auto-assigned based on current highest ID + 1

- **title**: String (The content of the todo item)
  - Type: str
  - Constraints: Non-empty string
  - Default: None (must be provided when creating task)

- **completed**: Boolean (Whether the task is completed)
  - Type: bool
  - Constraints: True or False
  - Default: False

### TaskList
Collection of Task objects stored in memory during application runtime:

- **tasks**: List of Task objects
  - Type: List[Task]
  - Constraints: Maintains insertion order, supports all CRUD operations
  - Default: Empty list

## State Transitions

### Task State Transitions
- **Incomplete → Complete**: When user executes "complete <id>" command
- **Complete → Incomplete**: Not supported in current requirements (one-way transition)

## Validation Rules

### Task Creation
- Title must be a non-empty string
- ID must be auto-incremented from the highest existing ID
- Completed status defaults to False

### Task Update
- Title can be modified to any non-empty string
- ID remains unchanged
- Completed status remains unchanged

### Task Deletion
- Task is removed from TaskList
- All references to the task are cleared
- No other tasks are affected

### Task Completion
- Completed status is set to True
- ID and title remain unchanged
- Task remains in TaskList

## Relationships
- TaskList contains multiple Task objects
- Each Task belongs to one TaskList (in memory)
- No relationships to external entities (in-memory only)