# Task Tracker - Complete Guide

## Project Structure

```
Task Traker/
├── task_tracker.py          # Original CLI application
├── task_manager.py          # Shared task management logic
├── gui_main.py             # Tkinter GUI application (NEW)
├── tasks.json              # Task data storage (shared)
├── run_gui.bat             # Batch file to run GUI
└── GUI_README.md           # GUI-specific documentation
```

## Two Interfaces

### 1. CLI Interface (Original)
```bash
python task_tracker.py add "My task"
python task_tracker.py list
python task_tracker.py mark-done 1
python task_tracker.py delete 1
```

### 2. GUI Interface (New)
```bash
python gui_main.py
# or double-click run_gui.bat
```

## GUI Features

### Main Components

1. **Input Field**
   - Enter task description
   - Press Enter or click "Add Task"

2. **Filter Options** (radio buttons)
   - All Active (Default) - Shows todo + in-progress tasks
   - All Tasks - Shows everything
   - Todo - Only incomplete tasks
   - In Progress - Tasks being worked on
   - Done - Completed tasks

3. **Task List**
   - Displays formatted tasks with ID and status
   - Scrollable list
   - Select task to perform actions

4. **Action Buttons**
   - **Mark In Progress**: Change status to "in-progress"
   - **Mark Done**: Complete a task
   - **Edit**: Update task description
   - **Delete**: Remove task (with confirmation)
   - **Refresh**: Reload task list

## Shared Data

Both CLI and GUI use the same `tasks.json` file. You can:
- Add tasks via GUI, manage via CLI
- Create tasks via CLI, view in GUI
- Complete interchangeability between interfaces

## Task Structure (tasks.json)

```json
{
    "id": 1,
    "description": "Task description",
    "status": "todo",  // or "in-progress", "done"
    "created_at": "20-05-2026 15:26:28",
    "update_at": null
}
```

## Programming Logic

Both interfaces use the same core logic:

### Common Operations
- **Add**: Creates task with auto-incrementing ID
- **Update**: Modifies task description and timestamp
- **Delete**: Removes task from list
- **Change Status**: Updates task state
- **List**: Filters and displays tasks

### Key Differences
- CLI: Command-line arguments
- GUI: Interactive buttons and dialogs

## Customization Tips

### Modify Window Size
Edit `gui_main.py`, line ~10:
```python
self.root.geometry("600x500")  # Change to desired width x height
```

### Add Colors
Update frame definitions:
```python
input_frame = ttk.Frame(self.root, padding="10", relief="sunken", borderwidth=2)
```

### Change Fonts
Update labels:
```python
ttk.Label(list_frame, text="Tasks:", font=("Arial", 12, "bold", "underline"))
```

## Running the Application

### Method 1: Command Line
```bash
cd "c:\Users\eduar\Projetos\Task Traker"
python gui_main.py
```

### Method 2: Batch File
```bash
Double-click run_gui.bat
```

### Method 3: Windows Shortcut
Create a shortcut to `run_gui.bat` and place on desktop

## Troubleshooting

### "No module named 'tkinter'"
- Windows: tkinter comes with Python, reinstall Python with tcl/tk option
- Linux: `sudo apt-get install python3-tk`
- macOS: `brew install python-tk@3.x`

### GUI doesn't appear
- Check if Python process is running
- Ensure no firewall is blocking
- Try running from different directory

### Tasks not saving
- Check file permissions on tasks.json
- Ensure `tasks.json` is not open in another program
- Verify disk space

## Future Enhancements

- Custom color schemes
- Dark mode option
- Task categories/tags
- Due dates
- Task search/filter by text
- Keyboard shortcuts
- Task statistics dashboard
