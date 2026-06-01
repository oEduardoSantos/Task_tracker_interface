# Task Tracker - Tkinter GUI

A graphical user interface for the Task Tracker application built with Python's tkinter module.

## Files

- `gui_main.py` - Main GUI application entry point
- `task_manager.py` - Task management logic (shared with CLI)
- `tasks.json` - Tasks data storage (shared with CLI)

## Features

- **Add Tasks**: Enter a task description and add it to your list
- **View Tasks**: Display tasks with multiple filter options
- **Filter Options**:
  - All Active (Todo + In Progress) - Default
  - All Tasks
  - Todo only
  - In Progress only
  - Done only
- **Edit Tasks**: Select a task and update its description
- **Change Status**: Mark tasks as "In Progress" or "Done"
- **Delete Tasks**: Remove tasks with confirmation
- **Dynamic List**: Tasks list updates automatically after any action

## How to Run

```bash
python gui_main.py
```

## Requirements

- Python 3.x with tkinter (usually included with Python)

## Usage

1. **Add a Task**: Type in the input field and click "Add Task" or press Enter
2. **Select a Task**: Click on any task in the list
3. **Perform Actions**: Use the buttons to mark status, edit, or delete tasks
4. **Filter Tasks**: Use the radio buttons to filter by status
5. **Refresh**: Click "Refresh" to reload the task list

## Data Storage

Tasks are stored in `tasks.json` in the same format as the CLI application, so you can use both the CLI and GUI interchangeably.

## Customization

The GUI is designed with basic aesthetics. You can customize:
- Window size: Modify `self.root.geometry("600x500")`
- Colors and fonts: Update the ttk Frames and Labels
- Button layout: Reorganize the button frames
