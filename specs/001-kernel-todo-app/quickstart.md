# Quickstart Guide: Phase I - The Kernel

**Feature**: 001-kernel-todo-app
**Date**: 2025-12-27
**Status**: Complete

## Getting Started

To run the kernel todo application:

1. Ensure you have Python 3.10+ installed
2. Run the application: `python todo.py`
3. The application will start and display a prompt waiting for commands

## Available Commands

### Add a Task
```
add <task title>
```
Example: `add Buy groceries`

### List All Tasks
```
list
```
Shows all tasks with format: `[ ] ID. Title` for incomplete tasks or `[x] ID. Title` for completed tasks

### Complete a Task
```
complete <task id>
```
Example: `complete 1`

### Update a Task Title
```
update <task id> <new title>
```
Example: `update 1 Updated task title`

### Delete a Task
```
delete <task id>
```
Example: `delete 1`

## Command Notes

- Commands are case-insensitive (e.g., "LIST", "list", and "List" all work)
- All commands with IDs will show an error if the ID doesn't exist
- Tasks are stored in memory only and will be lost when the application exits
- IDs are auto-assigned starting from 1 and incrementing for each new task

## Example Session

```
> add Buy groceries
Task added: 1 Buy groceries

> add Walk the dog
Task added: 2 Walk the dog

> list
[ ] 1. Buy groceries
[ ] 2. Walk the dog

> complete 1
Task 1 marked as completed.

> list
[x] 1. Buy groceries
[ ] 2. Walk the dog

> update 2 Take dog for a walk
Task 2 updated.

> list
[x] 1. Buy groceries
[ ] 2. Take dog for a walk

> delete 2
Task 2 deleted.

> list
[x] 1. Buy groceries
```