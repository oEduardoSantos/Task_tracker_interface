import json
from datetime import datetime
import os

class TaskManager:
    def __init__(self, tasks_file):
        self.tasks_file = tasks_file
        self.ensure_tasks_file()
    
    def ensure_tasks_file(self):
        """Create tasks.json if it doesn't exist"""
        if not os.path.exists(self.tasks_file):
            with open(self.tasks_file, 'w') as f:
                json.dump([], f, indent=4)
    
    def timestamp(self):
        """Get current timestamp"""
        return datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    
    def get_tasks(self):
        """Load all tasks from JSON file"""
        try:
            with open(self.tasks_file, 'r') as file:
                return json.load(file)
        except:
            return []
    
    def add_task(self, description):
        """Add a new task"""
        data = self.get_tasks()
        
        task_id = max([task.get("id", 0) for task in data], default=0) + 1
        
        new_task = {
            "id": task_id,
            "description": description,
            "status": "todo",
            "created_at": self.timestamp(),
            "update_at": None
        }
        
        data.append(new_task)
        self.save_tasks(data)
    
    def update_task(self, task_id, new_description):
        """Update task description"""
        data = self.get_tasks()
        
        for task in data:
            if task["id"] == task_id:
                task["description"] = new_description
                task["update_at"] = self.timestamp()
                break
        
        self.save_tasks(data)
    
    def delete_task(self, task_id):
        """Delete a task"""
        data = self.get_tasks()
        data = [task for task in data if task["id"] != task_id]
        self.save_tasks(data)
    
    def change_status(self, task_id, status):
        """Change task status"""
        data = self.get_tasks()
        
        for task in data:
            if task["id"] == task_id:
                task["status"] = status
                task["update_at"] = self.timestamp()
                break
        
        self.save_tasks(data)
    
    def save_tasks(self, data):
        """Save tasks to JSON file"""
        with open(self.tasks_file, 'w') as file:
            json.dump(data, file, indent=4)