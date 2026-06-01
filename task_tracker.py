import json
import sys
from datetime import datetime

class Task():
    def __init__(self, description, status='todo', id=None, created_at=None, update_at=None):
        self.description = description
        self.status = status

def main():
    try:
        command = sys.argv[1]
    except:
        input_error()

    match command:
        case 'add':
            task = Task(str(sys.argv[2]))
            task.created_at = timestamp()
            with open("tasks.json", 'r') as file:
                data = json.load(file)
            
            
            task.id = max([task["id"] for task in data],default=0) + 1
            data.append(task.__dict__)     
            with open("tasks.json", 'w') as file:
                json.dump(data, file, indent=4)

            print("Task Added")
        case 'update':
            try:
                task_id = int(sys.argv[2])
                update = str(sys.argv[3])
            except:
                input_error()
            
            with open('tasks.json', 'r') as file:
                data = json.load(file)

            task_found = False

            for item in data:
                if item['id'] == task_id:
                    item['description'] = update
                    item['update_at'] = timestamp()
                task_found = True
                break

            if task_found:
                print("Task Up-to-date")
                with open('tasks.json', 'w')as file:
                    json.dump(data, file, indent=4)
            else:
                id_error()
        case 'delete':
            try:
                delete_id = int(sys.argv[2]) 
            except:
                input_error()

            with open('tasks.json', 'r') as file:
                data = json.load(file)

            task_found = False

            for item in data:
                if item['id'] == delete_id:
                    user_input = input(f'Are you sure you want to delete? type "y" to delete \ntask description:{item['description']} \ntask id:{item['id']}\n')
                    if user_input == "y":
                        task_found = True
                        data.remove(item)
                        break
                    
            if task_found:
                print("Task deleted")
                with open('tasks.json', 'w') as file:
                    json.dump(data,file, indent=4)
            else:
                id_error()
        case 'mark-in-progress':
            change_status(sys.argv[2],'in-progress')
        case 'mark-done':   
            change_status(sys.argv[2],'done')
        case 'list':
            input_list = str(sys.argv[2]).lower() if len(sys.argv) > 2 else ''
            validate_input = ['todo', 'in-progress', 'done', '']
            with open('tasks.json', 'r') as file:
                data = json.load(file)
            if input_list in validate_input:    
                list_type(input_list, data)
            else: 
                input_error()
        case 'USAGE':
            input_error()
        case _:
            print("type USAGE to help")

def input_error():
    print('-> USAGE: \ntask-cli add (NEW TASK)\ntask-cli update (TASK ID) (TASK UPDATED)\ntask-cli delete (TASK ID)\ntask-cli mark-in-progress or mark-done (TASK ID)\ntask-cli list \ntask-cli list done,todo, in-progress')
    sys.exit()

def id_error():
    print('ID NOT FOUND')
    sys.exit()

def timestamp():
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

def change_status(task_id, status):
    try:
        task_id = int(task_id)
    except:
        input_error()

    with open('tasks.json', 'r') as file:
        data = json.load(file)
    task_found = False
    for item in data:
        if item['id'] == task_id:
            item['status'] = status
            task_found = True
            break
    
    if task_found:
        print(f'Marked {status}')
        with open('tasks.json', 'w') as file:
            json.dump(data,file,indent=4)
    else:
        id_error()

def list_type(type_list, data):
    
    if not data:
        print("no tasks found")
        sys.exit()

    if type_list == '':
        print("--- ALL TASKS ---")
        for item in data:
            print(f"ID:[{item['id']}] {item['description']} --> {item['status']}")
    else:
        print(f"-- Tasks Filtered by {type_list} ---")
        for item in data:
            if type_list == item['status']:
                print(f"ID:[{item['id']}] {item['description']}")

    sys.exit()

main()