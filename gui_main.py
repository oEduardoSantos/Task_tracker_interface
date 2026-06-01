import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
from task_manager import TaskManager
from tkinter import font as tkfont

class TaskTrackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Tracker")
        self.root.geometry("600x500")
        self.root.configure(bg="#000000")
        self.task_manager = TaskManager("tasks.json")
        self.current_filter = "all_active"
        
        self.setup_colors()
        self.setup_ui()
        self.refresh_task_list()
    
    def setup_colors(self):
        self.bg_dark = "#262525"
        self.bg_darker = "#2D2D2D"
        self.text_light = "#FFFFFF"
        self.button_dark_red = "#5A0303"
        self.button_dark_red_hover = "#4E0202"
        self.accent_red = "#343030"
        self.status_todo = "#4A7C8C"
        self.status_in_progress = "#FF8C00"
        self.status_done = "#2D5016"
        self.card_hover = "#2A2A2A"
    
    def setup_ui(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure('TFrame', background=self.bg_dark, relief='flat')
        self.style.configure('TLabel', background=self.bg_dark, foreground=self.text_light)
        self.style.configure('TButton', background=self.button_dark_red, foreground=self.text_light, borderwidth=0)
        self.style.map('TButton',
            background=[('active', self.button_dark_red_hover)],
            foreground=[('active', self.text_light)])
        self.style.configure('TRadiobutton', background=self.bg_dark, foreground=self.text_light)
        self.style.configure('TEntry', fieldbackground=self.bg_darker, foreground=self.text_light, borderwidth=1)
        
        # Top frame for input
        input_frame = ttk.Frame(self.root, style="TFrame", padding=12)
        input_frame.pack(fill=tk.X)
        
        label_input = tk.Label(input_frame, text="New Task:", bg=self.bg_dark, fg=self.text_light, font=("Arial", 10))
        label_input.pack(side=tk.LEFT, padx=5)
        self.task_entry = tk.Entry(input_frame, width=40, bg=self.bg_darker, fg=self.text_light, insertbackground=self.accent_red, relief=tk.FLAT, bd=2, font=("Arial", 10))
        self.task_entry.pack(side=tk.LEFT, padx=5)
        self.task_entry.bind('<Return>', lambda e: self.add_task())
        
        btn_add = tk.Button(input_frame, text="Add Task", command=self.add_task, bg=self.button_dark_red, fg=self.text_light, activebackground=self.button_dark_red_hover, activeforeground=self.text_light, relief=tk.FLAT, cursor="hand2", font=("Arial", 10, "bold"), padx=10, pady=4)
        btn_add.pack(side=tk.LEFT, padx=15)
        
        # Filter frame
        filter_frame = tk.Frame(self.root, bg=self.bg_dark, padx=15, pady=8)
        filter_frame.pack(fill=tk.X)
        
        label_filter = tk.Label(filter_frame, text="Filter:", bg=self.bg_dark, fg=self.text_light, font=("Arial", 9))
        label_filter.pack(side=tk.LEFT, padx=5)
        self.filter_var = tk.StringVar(value="all_active")
        
        filters = [
            ("All Active", "all_active"),
            ("All", "all"),
            ("Todo", "todo"),
            ("In Progress", "in-progress"),
            ("Done", "done"),
        ]
        
        for label, value in filters:
            rb = tk.Radiobutton(
                filter_frame, 
                text=label, 
                variable=self.filter_var, 
                value=value,
                command=self.apply_filter,
                bg=self.bg_dark, fg=self.text_light, activebackground=self.bg_dark, activeforeground=self.accent_red, selectcolor=self.button_dark_red, font=("Arial", 9)
            )
            rb.pack(side=tk.LEFT, padx=8)
        
        # List frame with scrollbar - Custom scrollable task list
        list_frame = tk.Frame(self.root, bg=self.bg_dark, padx=0, pady=10)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        label_tasks = tk.Label(list_frame, text="Tasks", bg=self.bg_dark, fg=self.accent_red, font=("Arial", 12, "bold"), padx=15)
        label_tasks.pack(anchor=tk.W, pady=(0, 5))
        
        # Create canvas with scrollbar for custom task list
        canvas_frame = tk.Frame(list_frame, bg=self.bg_dark)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10)
        
        scrollbar = tk.Scrollbar(canvas_frame, bg=self.button_dark_red, activebackground=self.button_dark_red_hover, troughcolor=self.bg_darker)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_canvas = tk.Canvas(canvas_frame, bg=self.bg_dark, highlightthickness=0, yscrollcommand=scrollbar.set)
        self.task_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.task_canvas.yview)
        
        self.task_frame = tk.Frame(self.task_canvas, bg=self.bg_dark)
        self.task_canvas_window = self.task_canvas.create_window((0, 0), window=self.task_frame, anchor=tk.NW)
        
        self.task_canvas.bind('<MouseWheel>', lambda e: self.task_canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        self.task_canvas.bind('<Button-4>', lambda e: self.task_canvas.yview_scroll(-1, "units"))
        self.task_canvas.bind('<Button-5>', lambda e: self.task_canvas.yview_scroll(1, "units"))
        
        # Action buttons frame
        button_frame = tk.Frame(self.root, bg=self.bg_dark, padx=15, pady=12)
        button_frame.pack(fill=tk.X)
        
        btn_in_progress = tk.Button(button_frame, text="Mark In Progress", command=self.mark_in_progress, bg=self.button_dark_red, fg=self.text_light, activebackground=self.button_dark_red_hover, activeforeground=self.text_light, relief=tk.FLAT, cursor="hand2", font=("Arial", 9), padx=8, pady=3)
        btn_in_progress.pack(side=tk.LEFT, padx=4)
        
        btn_done = tk.Button(button_frame, text="Mark Done", command=self.mark_done, bg=self.button_dark_red, fg=self.text_light, activebackground=self.button_dark_red_hover, activeforeground=self.text_light, relief=tk.FLAT, cursor="hand2", font=("Arial", 9), padx=8, pady=3)
        btn_done.pack(side=tk.LEFT, padx=4)
        
        btn_edit = tk.Button(button_frame, text="Edit", command=self.edit_task, bg=self.button_dark_red, fg=self.text_light, activebackground=self.button_dark_red_hover, activeforeground=self.text_light, relief=tk.FLAT, cursor="hand2", font=("Arial", 9), padx=8, pady=3)
        btn_edit.pack(side=tk.LEFT, padx=4)
        
        btn_delete = tk.Button(button_frame, text="Delete", command=self.delete_task, bg=self.button_dark_red, fg=self.text_light, activebackground=self.button_dark_red_hover, activeforeground=self.text_light, relief=tk.FLAT, cursor="hand2", font=("Arial", 9), padx=8, pady=3)
        btn_delete.pack(side=tk.LEFT, padx=4)
        
        btn_refresh = tk.Button(button_frame, text="Refresh", command=self.refresh_task_list, bg=self.button_dark_red, fg=self.text_light, activebackground=self.button_dark_red_hover, activeforeground=self.text_light, relief=tk.FLAT, cursor="hand2", font=("Arial", 9), padx=8, pady=3)
        btn_refresh.pack(side=tk.LEFT, padx=4)
        
        self.task_items = {}
        self.selected_task_id = None
    
    def add_task(self):
        description = self.task_entry.get().strip()
        if not description:
            messagebox.showwarning("Input Error", "Please enter a task description")
            return
        
        self.task_manager.add_task(description)
        self.task_entry.delete(0, tk.END)
        self.refresh_task_list()
        messagebox.showinfo("Success", "Task added successfully!")
    
    def apply_filter(self):
        self.refresh_task_list()
    
    def refresh_task_list(self):
        for widget in self.task_frame.winfo_children():
            widget.destroy()
        
        self.task_items = {}
        tasks = self.task_manager.get_tasks()
        
        if not tasks:
            no_tasks_label = tk.Label(self.task_frame, text="No tasks found", bg=self.bg_dark, fg=self.text_light, font=("Arial", 11))
            no_tasks_label.pack(pady=20)
            self.task_frame.update_idletasks()
            self.task_canvas.configure(scrollregion=self.task_canvas.bbox("all"))
            return
        
        filter_type = self.filter_var.get()
        
        for task in tasks:
            should_display = False
            
            if filter_type == "all_active":
                should_display = task["status"] in ["todo", "in-progress"]
            elif filter_type == "all":
                should_display = True
            elif filter_type == task["status"]:
                should_display = True
            
            if should_display:
                self.create_task_card(task)
        
        self.task_frame.update_idletasks()
        self.task_canvas.configure(scrollregion=self.task_canvas.bbox("all"))
    
    def create_task_card(self, task):
        task_id = task["id"]
        
        card = tk.Frame(self.task_frame, bg=self.bg_darker, relief=tk.RAISED, bd=0, highlightthickness=0)
        card.pack(fill=tk.X, padx=0, pady=4)
        
        status_colors = {
            "todo": self.status_todo,
            "in-progress": self.status_in_progress,
            "done": self.status_done
        }
        status_color = status_colors.get(task["status"], self.text_light)
        
        status_badge = tk.Label(
            card, 
            text=task["status"].upper().replace("-", " "), 
            bg=status_color, 
            fg="white" if task["status"] != "done" else self.text_light,
            font=("Arial", 8, "bold"),
            padx=8,
            pady=2,
            width=12
        )
        status_badge.pack(side=tk.LEFT, padx=8, pady=8)
        
        content_frame = tk.Frame(card, bg=self.bg_darker)
        content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        desc_label = tk.Label(
            content_frame, 
            text=task["description"], 
            bg=self.bg_darker, 
            fg=self.text_light,
            font=("Arial", 11),
            wraplength=350,
            justify=tk.LEFT
        )
        desc_label.pack(anchor=tk.W)
        
        id_label = tk.Label(
            content_frame, 
            text=f"ID: {task['id']}", 
            bg=self.bg_darker, 
            fg="#999999",
            font=("Arial", 8)
        )
        id_label.pack(anchor=tk.W)
        
        card.bind("<Button-1>", lambda e: self.select_task(task_id, card))
        desc_label.bind("<Button-1>", lambda e: self.select_task(task_id, card))
        id_label.bind("<Button-1>", lambda e: self.select_task(task_id, card))
        status_badge.bind("<Button-1>", lambda e: self.select_task(task_id, card))
        content_frame.bind("<Button-1>", lambda e: self.select_task(task_id, card))
        
        card.bind("<Enter>", lambda e: card.configure(bg=self.card_hover))
        card.bind("<Leave>", lambda e: self.update_card_bg(card, task_id))
        
        self.task_items[task_id] = {"card": card, "task": task}
    
    def select_task(self, task_id, card):
        if self.selected_task_id is not None and self.selected_task_id in self.task_items:
            old_card = self.task_items[self.selected_task_id]["card"]
            old_card.configure(bg=self.bg_darker)
        
        self.selected_task_id = task_id
        card.configure(bg=self.accent_red)
        for child in card.winfo_children():
            if isinstance(child, tk.Label):
                child.configure(bg=self.accent_red)
            elif isinstance(child, tk.Frame):
                child.configure(bg=self.accent_red)
    
    def update_card_bg(self, card, task_id):
        if task_id == self.selected_task_id:
            card.configure(bg=self.accent_red)
        else:
            card.configure(bg=self.bg_darker)
    
    def get_selected_task_id(self):
        if self.selected_task_id is None:
            messagebox.showwarning("Selection Error", "Please click on a task to select it")
            return None
        return self.selected_task_id
    
    def mark_in_progress(self):
        task_id = self.get_selected_task_id()
        if task_id is not None:
            self.task_manager.change_status(task_id, "in-progress")
            self.refresh_task_list()
            messagebox.showinfo("Success", "Task marked as in progress!")
    
    def mark_done(self):
        task_id = self.get_selected_task_id()
        if task_id is not None:
            self.task_manager.change_status(task_id, "done")
            self.refresh_task_list()
            messagebox.showinfo("Success", "Task marked as done!")
    
    def edit_task(self):
        task_id = self.get_selected_task_id()
        if task_id is None:
            return
        
        tasks = self.task_manager.get_tasks()
        task = next((t for t in tasks if t["id"] == task_id), None)
        
        if not task:
            messagebox.showerror("Error", "Task not found")
            return
        
        new_description = simpledialog.askstring(
            "Edit Task", 
            "Enter new task description:", 
            initialvalue=task["description"]
        )
        
        if new_description is not None and new_description.strip():
            self.task_manager.update_task(task_id, new_description.strip())
            self.refresh_task_list()
            messagebox.showinfo("Success", "Task updated successfully!")
    
    def delete_task(self):
        task_id = self.get_selected_task_id()
        if task_id is None:
            return
        
        tasks = self.task_manager.get_tasks()
        task = next((t for t in tasks if t["id"] == task_id), None)
        
        if not task:
            messagebox.showerror("Error", "Task not found")
            return
        
        response = messagebox.askyesno(
            "Confirm Delete", 
            f"Are you sure you want to delete?\n\nTask: {task['description']}\nID: {task['id']}"
        )
        
        if response:
            self.task_manager.delete_task(task_id)
            self.refresh_task_list()
            messagebox.showinfo("Success", "Task deleted!")

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskTrackerGUI(root)
    root.mainloop()
